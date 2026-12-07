# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'workspace/mengzi/mkquotes.py'
s = open(p, encoding='utf-8').read()
pairs = [
    ("('q003', 'mengzi_lianghuiwang_shang', '卒然問曰', '不嗜殺人者能一之。', '梁惠王上6；定於一'),",
     "('q003', 'mengzi_lianghuiwang_shang', '如有不嗜殺人者', '沛然誰能御之', '梁惠王上6；不嗜殺人者能一之'),"),
    ("'殘賊之人謂之『一夫』。聞誅一夫紂矣，未聞弒君也。', '梁惠王下8；誅一夫'),",
     "'殘賊之人謂之『一夫』。聞誅一夫紂矣，未聞弒君也。」', '梁惠王下8；誅一夫'),"),
    ("('q012', 'mengzi_gongsunchou_shang', '我善養吾浩然之氣', '而又害之。',",
     "('q012', 'mengzi_gongsunchou_shang', '敢問何謂浩然之氣', '而又害之。',"),
    ("('q013', 'mengzi_gongsunchou_shang', '何謂知言？', '必從吾言矣。',",
     "('q013', 'mengzi_gongsunchou_shang', '詖辭知其所蔽', '必從吾言矣。」',"),
    ("'人之所以異於禽獸者幾希', '去之',", "'人之所以異於禽獸者幾希', '君子存之',"),
    ("'老吾老', '以及人之老',", "'老吾老', '天下可運於掌',"),
    ("('q085', 'sishu_mengzi_xushuo', '史記列傳曰', '作孟子七篇', '朱子孟子序說引史記'),",
     "('q085', 'sishu_mengzi_xushuo', '漢書注云：「字子車', '未知是否？', '朱子孟子序說；字子車／子輿與親受業子思之疑'),"),
]
for a, b in pairs:
    if a not in s:
        print('MISS', a[:60])
    s = s.replace(a, b)

extra = """    ('q111', 'mengzi_gaozi_xia', '今之事君者', '是輔桀也', '告子下9；今之所謂良臣，古之所謂民賊'),
"""
anchor = "    ('q101', 'zouxian_mengzimiao_bei',"
if anchor in s:
    s = s.replace(anchor, extra + anchor, 1)
else:
    print('anchor missing')
open(p, 'w', encoding='utf-8').write(s)
print('patch4 ok')
