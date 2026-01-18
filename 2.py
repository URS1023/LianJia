import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib import font_manager

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']  # 使用黑体
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 读取CSV文件
beijing = pd.read_csv('beijing.csv')
shanghai = pd.read_csv('shanghai.csv')
shenzhen = pd.read_csv('shenzhen.csv')
chongqing = pd.read_csv('chongqing.csv')
guangzhou = pd.read_csv('guangzhou.csv')

# 合并数据
cities = {'北京': beijing, '上海': shanghai, '深圳': shenzhen, '重庆': chongqing, '广州': guangzhou}

# 确保价格和每平米价格是数值型
for city, data in cities.items():
    data['价格'] = pd.to_numeric(data['价格'], errors='coerce')
    data['每平米价格'] = pd.to_numeric(data['每平米价格'], errors='coerce')

# 计算租金统计数据
rent_stats = {}
for city, data in cities.items():
    rent_stats[city] = {
        '均价': data['价格'].mean(),
        '最高价': data['价格'].max(),
        '最低价': data['价格'].min(),
        '中位数': data['价格'].median(),
        '单位面积均价': data['每平米价格'].mean(),
        '单位面积最高价': data['每平米价格'].max(),
        '单位面积最低价': data['每平米价格'].min(),
        '单位面积中位数': data['每平米价格'].median()
    }

# 转换为DataFrame
rent_stats_df = pd.DataFrame(rent_stats).T

# 可视化
plt.figure(figsize=(12, 6))
sns.barplot(data=rent_stats_df[['均价', '最高价', '最低价', '中位数']])
plt.title('各城市租金统计')
plt.ylabel('租金 (元)')
plt.show()

plt.figure(figsize=(12, 6))
sns.barplot(data=rent_stats_df[['单位面积均价', '单位面积最高价', '单位面积最低价', '单位面积中位数']])
plt.title('各城市单位面积租金统计')
plt.ylabel('单位面积租金 (元/平米)')
plt.show()

# 计算不同户型的租金统计数据
room_types = {
    '1室': r'1室|1房间',
    '2室': r'2室|2房间',
    '3室': r'3室|3房间'
}
room_stats = {city: {} for city in cities}

for city, data in cities.items():
    # 去除房型字段中的空格
    data['房型'] = data['房型'].str.replace(' ', '')
    
    for room, pattern in room_types.items():
        # 使用正则表达式进行匹配，确保匹配到正确的房型
        room_data = data[data['房型'].str.contains(pattern, na=False, regex=True)]
        
        if not room_data.empty:
            room_stats[city][room] = {
                '均价': room_data['价格'].mean(),
                '最高价': room_data['价格'].max(),
                '最低价': room_data['价格'].min(),
                '中位数': room_data['价格'].median()
            }
        else:
            room_stats[city][room] = {
                '均价': None,
                '最高价': None,
                '最低价': None,
                '中位数': None
            }

# 转换为DataFrame
room_stats_df = pd.DataFrame(room_stats).T

# 确保数据为数值型
room_stats_df = room_stats_df.apply(pd.to_numeric, errors='coerce')

# 可视化
room_stats_df.plot(kind='bar', figsize=(14, 7), title='不同户型租金统计')
plt.ylabel('租金 (元)')
plt.show()

# 提取板块信息并计算租金均价
district_avg_rent = {}
district_counts = {}
for city, data in cities.items():
    # 确保标题列为字符串类型，并处理缺失值
    data['标题'] = data['标题'].astype(str).fillna('')
    # 提取板块信息
    data['板块'] = data['标题'].apply(lambda x: x.split('-')[1] if len(x.split('-')) > 1 else None)
    print(data['板块'])
    # 计算板块的租金均价
    district_avg_rent[city] = data.dropna(subset=['板块']).groupby('板块')['价格'].mean()
    # 统计板块数量
    district_counts[city] = data['板块'].nunique()

# 输出每个城市的板块数量
for city, count in district_counts.items():
    print(f"{city}有{count}个板块")

# 可视化
for city, avg_rent in district_avg_rent.items():
    plt.figure(figsize=(10, 5))
    avg_rent.plot(kind='bar', title=f'{city}不同板块租金均价')
    plt.ylabel('均价 (元)')
    plt.savefig(f'{city}_district_avg_rent.png')  # 保存图表为图片
    plt.show()

# 计算不同朝向的单位面积租金分布
orientation_rent = {city: data.groupby('朝向')['每平米价格'].mean() for city, data in cities.items()}

# 可视化
for city, rent in orientation_rent.items():
    plt.figure(figsize=(10, 5))
    rent.plot(kind='bar', title=f'{city}不同朝向单位面积租金分布')
    plt.ylabel('单位面积租金 (元/平米)')
    plt.savefig(f'{city}_orientation_rent.png')  # 保存图表为图片
    plt.show()

# 假设的人均GDP数据
gdp_data = {'北京': 164000, '上海': 173000, '深圳': 183000, '重庆': 85000, '广州': 158000}

# 计算单位面积租金均价
avg_unit_rent = {city: data['每平米价格'].mean() for city, data in cities.items()}

# 可视化
plt.figure(figsize=(10, 6))
plt.scatter(gdp_data.values(), avg_unit_rent.values())
plt.title('人均GDP与单位面积租金均价的关系')
plt.xlabel('人均GDP (元)')
plt.ylabel('单位面积租金均价 (元/平米)')
plt.savefig('gdp_vs_avg_unit_rent.png')  # 保存图表为图片
plt.show()

# 假设的平均工资数据
salary_data = {'北京': 12000, '上海': 13000, '深圳': 14000, '重庆': 7000, '广州': 11000}

# 可视化
plt.figure(figsize=(10, 6))
plt.scatter(salary_data.values(), avg_unit_rent.values())
plt.title('平均工资与单位面积租金均价的关系')
plt.xlabel('平均工资 (元)')
plt.ylabel('单位面积租金均价 (元/平米)')
plt.savefig('salary_vs_avg_unit_rent.png')  # 保存图表为图片
plt.show()
