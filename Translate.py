import re
import pandas as pd
from deep_translator import GoogleTranslator

# Regex nhận diện ký tự tiếng Trung
chinese_pattern = re.compile(u'[\u4e00-\u9fff]')

def contains_chinese(text):
    return bool(chinese_pattern.search(text))

def translate_cell(cell):
    if isinstance(cell, str) and contains_chinese(cell):
        try:
            return GoogleTranslator(source="zh-CN", target="vi").translate(cell)
        except:
            return cell
    return cell  # giữ nguyên nếu không có tiếng Trung hoặc là số

# Đọc file Excel gốc
df = pd.read_excel("VNF Test Program Verify Check List.xlsx")

# Áp dụng dịch cho từng ô
df_translated = df.applymap(translate_cell)

# Lưu ra file mới
df_translated.to_excel("output_translated.xlsx", index=False)

