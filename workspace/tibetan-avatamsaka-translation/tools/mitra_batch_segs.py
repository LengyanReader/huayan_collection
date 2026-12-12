# -*- coding: utf-8 -*-
"""定向批量试译（跳过 needs_review 段）：--chapter 19 --segs 3,4,5,6。

与 mitra_batch_translate.py 同口径（提示词/复读截断/meta 字段/逐语种落盘），
仅增加按段号圈定 todo，避免误译已转 m5_review 的名表段（seg2）。
断点可续：已有 zh/en 的语种跳过；两语齐备才置 done。
"""
import io, json, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mitra_batch_translate import PROMPT_ZH, PROMPT_EN, MODEL, dedup_truncate, log  # noqa: E402


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--chapter', type=int, required=True)
    ap.add_argument('--segs', required=True, help='逗号分隔段号，如 3,4,5,6')
    a = ap.parse_args()
    want = set(int(x) for x in a.segs.split(',') if x.strip())
    if a.chapter == 1:
        path = 'data/translation/tibetan_avatamsaka_trilingual_segments.json'
    else:
        path = 'data/translation/tibetan_avatamsaka_trilingual_segments_ch%d.json' % a.chapter
    doc = json.loads(io.open(path, encoding='utf-8').read())
    todo = [s for s in doc['segments']
            if s['no'] in want and s.get('status') != 'done']
    log('targeted file=%s chapter=%d segs=%s todo=%s'
        % (path, a.chapter, sorted(want), [s['no'] for s in todo]))
    if not todo:
        log('nothing to do'); return

    t0 = time.time()
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(MODEL, local_files_only=True)
    log('tokenizer ready %.1fs' % (time.time() - t0))
    t1 = time.time()
    torch.set_num_threads(os.cpu_count() or 8)
    model = AutoModelForCausalLM.from_pretrained(
        MODEL, dtype=torch.bfloat16, device_map='cpu', local_files_only=True)
    model.eval()
    log('model ready %.1fs dtype=%s threads=%d'
        % (time.time() - t1, model.dtype, torch.get_num_threads()))

    def save():
        io.open(path, 'w', encoding='utf-8').write(
            json.dumps(doc, ensure_ascii=False, indent=1))

    for s in todo:
        bo = s['bo']
        for lang, prompt, key in (('zh', PROMPT_ZH, 'zh'), ('en', PROMPT_EN, 'en')):
            if s.get(key):
                continue
            msgs = [{'role': 'user', 'content': prompt + bo}]
            inputs = tok.apply_chat_template(msgs, add_generation_prompt=True,
                                              return_dict=True, return_tensors='pt',
                                              enable_thinking=False)
            mn = min(600, max(200, len(bo)))
            t2 = time.time()
            with torch.no_grad():
                out = model.generate(**inputs, max_new_tokens=mn, do_sample=False,
                                      no_repeat_ngram_size=8,
                                      pad_token_id=tok.eos_token_id)
            raw = tok.decode(out[0][inputs['input_ids'].shape[1]:],
                             skip_special_tokens=True)
            gen, clipped = dedup_truncate(raw)
            s[key] = gen
            s[key + '_meta'] = {
                'model': MODEL, 'engine': 'mitra-qwen35-translate 9B bf16 CPU',
                'revisions': 0, 'schooling': '\u672a\u6821\u8ba2',
                'gen_s': round(time.time() - t2, 1),
                'out_tokens': int(out.shape[1] - inputs['input_ids'].shape[1]),
                'max_new': mn,
                'clipped_repeat': clipped,
                'ts': time.strftime('%Y-%m-%dT%H:%M:%S')}
            log('seg%d %s chars=%d gen=%.1fs max_new=%d clipped=%s :: %s'
                % (s['no'], lang, len(gen), time.time() - t2, mn, clipped, gen[:60]))
            save()
        if s.get('zh') and s.get('en'):
            s['status'] = 'done'
            save()
            log('seg%d done' % s['no'])
        else:
            log('seg%d INCOMPLETE zh=%s en=%s'
                % (s['no'], bool(s.get('zh')), bool(s.get('en'))))
    log('TARGETED ALL DONE %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
