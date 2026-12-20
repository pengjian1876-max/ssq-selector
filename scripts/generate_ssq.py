"""
双色球选号工具生成脚本
从大乐透选号工具自动生成双色球版本
"""
import re

# 读取大乐透文件
with open(r'C:\Users\daina\WorkBuddy\2026-07-03-16-00-46\dlt-selector.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 系统性替换
replacements = [
    # 标题和名称
    ('大乐透智能选号工具', '双色球智能选号工具'),
    ('大乐透', '双色球'),
    
    # 区域名称
    ('前区', '红球'),
    ('后区', '蓝球'),
    
    # 变量名
    ('selectedFront', 'selectedRed'),
    ('selectedBack', 'selectedBlue'),
    ('frontGrid', 'redGrid'),
    ('backGrid', 'blueGrid'),
    ('frontDan', 'redDan'),
    ('frontTuo', 'redTuo'),
    ('backDan', 'blueDan'),
    ('backTuo', 'blueTuo'),
    ('frontCount', 'redCount'),
    ('backCount', 'blueCount'),
    ('frontTarget', 'redTarget'),
    ('backTarget', 'blueTarget'),
    ('frontConfigNum', 'redConfigNum'),
    ('backConfigNum', 'blueConfigNum'),
    ('frontConfigBtns', 'redConfigBtns'),
    ('backConfigBtns', 'blueConfigBtns'),
    ('compoundFrontCount', 'compoundRedCount'),
    ('compoundBackCount', 'compoundBlueCount'),
    
    # 数据和API
    ('DLT_API', 'SSQ_API'),
    ('CACHE_KEY', 'SSQ_CACHE_KEY'),
    ('FALLBACK_LOTTERY_DATA', 'SSQ_FALLBACK_DATA'),
    ('dlt_pick_history', 'ssq_pick_history'),
    ('type=dlt', 'type=ssq'),
    
    # 号码范围
    ('i <= 35', 'i <= 33'),
    ('i <= 12', 'i <= 16'),
    ('max: 35', 'max: 33'),
    ('max: 12', 'max: 16'),
    
    # 选号数量
    ('选5个', '选6个'),
    ('选2个', '选1个'),
    ('5个号码', '6个号码'),
    ('2个号码', '1个号码'),
    ('前区5', '红球6'),
    ('后区2', '蓝球1'),
    ('5+', '6+'),
    ('+2', '+1'),
    
    # 组合计算
    ('combination(compoundFrontCount, 5)', 'combination(compoundRedCount, 6)'),
    ('combination(compoundBackCount, 2)', 'combination(compoundBlueCount, 1)'),
    ('combination(selectedFront.size, 5)', 'combination(selectedRed.size, 6)'),
    ('combination(selectedBack.size, 2)', 'combination(selectedBlue.size, 1)'),
    
    # HTML ID
    ('id="frontGrid"', 'id="redGrid"'),
    ('id="backGrid"', 'id="blueGrid"'),
    ('id="frontDanGrid"', 'id="redDanGrid"'),
    ('id="frontTuoGrid"', 'id="redTuoGrid"'),
    ('id="backDanGrid"', 'id="blueDanGrid"'),
    ('id="backTuoGrid"', 'id="blueTuoGrid"'),
    
    # 提示文本
    ('（01-35', '（01-33'),
    ('（01-12', '（01-16'),
    ('前区胆码', '红球胆码'),
    ('前区拖码', '红球拖码'),
    ('后区胆码', '蓝球选号'),
    ('后区拖码', '蓝球选号'),
]

# 应用替换
for old, new in replacements:
    content = content.replace(old, new)

# 特殊处理：修改中奖规则（双色球有6个奖级）
# 需要先删除大乐透的中奖规则，然后添加双色球的规则

# 修改红球热号/冷号标题
content = content.replace('前区热号', '红球热号')
content = content.replace('前区冷号', '红球冷号')
content = content.replace('后区热号', '蓝球热号')
content = content.replace('后区冷号', '蓝球冷号')

# 修改频率表标题
content = content.replace('前区号码出现频率', '红球号码出现频率')
content = content.replace('后区号码出现频率', '蓝球号码出现频率')

# 修改遗漏分析标题
content = content.replace('前区遗漏分析', '红球遗漏分析')
content = content.replace('后区遗漏分析', '蓝球遗漏分析')

# 修改胆拖说明
content = content.replace('后区选0-1个胆码', '蓝球选1个')
content = content.replace('至少(2-胆码数)个拖码', '')

# 写入新文件
with open(r'C:\Users\daina\WorkBuddy\2026-07-03-16-00-46\ssq-selector-auto.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('双色球选号工具已生成：ssq-selector-auto.html')
print('请检查文件并根据需要进行调整。')
