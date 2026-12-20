import re

with open('ssq-selector-full.html', 'r', encoding='utf-8') as f:
    html = f.read()

fb_start = html.find('const FALLBACK_LOTTERY_DATA = [')
fb_section = html[fb_start:]
fb_end = fb_section.find('];')
fb_data = fb_section[:fb_end+2]

pattern = r'f:\[([^\]]+)\],b:\[([^\]]+)\]'
entries = re.findall(pattern, fb_data)

wrong = 0
for f_str, b_str in entries:
    f_count = len(f_str.split(','))
    b_count = len(b_str.split(','))
    if f_count != 6 or b_count != 1:
        wrong += 1
        if wrong <= 5:
            print(f'  WRONG: f=[{f_str}] ({f_count}), b=[{b_str}] ({b_count})')

print(f'Total entries: {len(entries)}')
print(f'Wrong format: {wrong}')
if wrong == 0:
    print('ALL OK - 6 red + 1 blue format')

# Also check mapAPIToData
print()
print('--- mapAPIToData check ---')
idx = html.find('function mapAPIToData')
snippet = html[idx:idx+400]
has_six = 'parseInt(item.six)' in snippet
has_seven_only = 'parseInt(item.seven)]' in snippet and 'parseInt(item.six), parseInt(item.seven)]' not in snippet
print(f'Has parseInt(item.six): {has_six}')
print(f'Blue ball is only seven: {has_seven_only}')

# Check renderHistory odd ratio
print()
print('--- Odd/even ratio check ---')
print(f'6-odd in html: {"6-odd" in html}')
print(f'5-odd residual: {"5-odd" in html}')
print(f'6 - odd in html: {"6 - odd" in html}')
print(f'5 - odd residual: {"5 - odd" in html}')

# Check cache key
print()
print('--- Cache key check ---')
print(f'ssq_lottery_data_v2: {"ssq_lottery_data_v2" in html}')
print(f'Old cache cleanup: {html.count("removeItem")}')
