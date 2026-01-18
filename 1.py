import pandas as pd
import re
import os

def extract_area(text):
    """提取面积数字"""
    if pd.isna(text):
        return None
    match = re.search(r'(\d+\.?\d*)㎡', str(text))
    return float(match.group(1)) if match else None

def extract_price(text):
    """提取价格"""
    if pd.isna(text):
        return None
    match = re.search(r'(\d+)', str(text))
    return int(match.group(1)) if match else None

def extract_room_type(text):
    """提取房型"""
    if pd.isna(text):
        return None
    match = re.search(r'(\d+)室(\d+)厅(\d+)卫', str(text))
    return f"{match.group(1)}室{match.group(2)}厅{match.group(3)}卫" if match else None

def extract_direction(text):
    """提取朝向"""
    if pd.isna(text):
        return None
    match = re.search(r'/([东南西北 ]+)/', str(text))
    return match.group(1).strip() if match else None

def clean_text(text):
    """清理文本：去除换行符和多余空格"""
    if pd.isna(text):
        return None
    return re.sub(r'\s+', ' ', str(text)).strip()

def process_title(text):
    """处理标题：去除换行符和多余空格，用-连接"""
    if pd.isna(text):
        return None
    text = clean_text(text)
    return text.replace(' ', '-')

def classify_city(url):
    """根据链接判断城市"""
    if pd.isna(url):
        return None
    city_patterns = {
        'cq': '重庆',
        'bj': '北京',
        'sh': '上海',
        'gz': '广州',
        'sz': '深圳'
    }
    for code, city in city_patterns.items():
        if f'https://{code}.lianjia.com' in str(url):
            return city
    return None

def main():
    # 读取CSV文件
    df = pd.read_csv('全部4.csv')
    
    # 数据处理
    df_processed = pd.DataFrame()
    
    # 提取并处理数据
    df_processed['标题'] = df['标题'].apply(process_title)
    df_processed['面积'] = df['标题'].apply(extract_area)
    df_processed['价格'] = df['内容5'].apply(extract_price)
    df_processed['房型'] = df['标题'].apply(extract_room_type)
    df_processed['朝向'] = df['标题'].apply(extract_direction)
    df_processed['区域'] = df['内容1'].apply(clean_text)
    df_processed['商圈'] = df['内容2'].apply(clean_text)
    df_processed['关键词'] = df['关键词'].apply(clean_text)
    df_processed['品牌'] = df['brand'].apply(clean_text)
    df_processed['发布时间'] = df['时间'].apply(clean_text)
    df_processed['每平米价格'] = (df_processed['价格'] / df_processed['面积']).round(2)
    
    # 添加城市分类
    df_processed['城市'] = df['内容'].apply(classify_city)
    
    # 按城市分类并保存
    cities = {
        '重庆': 'chongqing.csv',
        '北京': 'beijing.csv',
        '上海': 'shanghai.csv',
        '广州': 'guangzhou.csv',
        '深圳': 'shenzhen.csv'
    }
    
    # 分别保存各个城市的数据
    for city, filename in cities.items():
        city_data = df_processed[df_processed['城市'] == city]
        if not city_data.empty:
            # 检查文件是否存在，决定是否写入表头
            if os.path.exists(filename):
                city_data.to_csv(filename, mode='a', header=False, index=False, encoding='utf-8-sig')
            else:
                city_data.to_csv(filename, mode='w', header=True, index=False, encoding='utf-8-sig')
            print(f"{city}数据已保存到{filename}，共{len(city_data)}条记录")
    
    # 统计各城市数据量
    city_counts = df_processed['城市'].value_counts()
    print("\n各城市数据统计：")
    print(city_counts)
    
    # 保存完整处理后的数据
    df_processed.to_csv('processed_data.csv', index=False, encoding='utf-8-sig')

if __name__ == "__main__":
    main()
