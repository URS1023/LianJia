import time
import random
import os
import json
import csv
import re
import requests
from lxml import etree
import urllib3
from get_proxy import get_proxy
import sys
import io
# sys.stdout = io.TextIOWrapper(sys.stdout.buffer,encoding='gb18030')         #改变标准输出的默认编码
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

with open('./data/USER_AGENTS.json', 'r', encoding='UTF-8') as file:
    USER_AGENTS = json.load(file)
with open('./data/CITY_CODE.json', 'r', encoding='UTF-8') as file:
    CITY_CODE = json.load(file)
IMAGE_PATH = os.path.join('..', 'result', 'image')
INFORMATION_PATH = os.path.join('..', 'result', 'information')


def get_html(url: str, headers: dict) -> str:
    """网络请求, 获取页面 html 代码"""
    cookies = {
        'lianjia_uuid': '8d68a8f2-2494-4a13-9311-808599eb7d8d',
        'Hm_lvt_46bf127ac9b856df503ec2dbf942b67e': '1735840519',
        'HMACCOUNT': '745098243197F4EC',
        'sajssdk_2015_cross_new_user': '1',
        'sensorsdata2015jssdkcross': '%7B%22distinct_id%22%3A%2219428285d2250d-0f5fdb70a4c5c9-26011851-1474560-19428285d2367c%22%2C%22%24device_id%22%3A%2219428285d2250d-0f5fdb70a4c5c9-26011851-1474560-19428285d2367c%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E8%87%AA%E7%84%B6%E6%90%9C%E7%B4%A2%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fwww.bing.com%2F%22%2C%22%24latest_referrer_host%22%3A%22www.bing.com%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D',
        '_jzqa': '1.4088189366395448000.1735840522.1735840522.1735840522.1',
        '_jzqc': '1',
        '_jzqx': '1.1735840522.1735840522.1.jzqsr=bing%2Ecom|jzqct=/.-',
        '_jzqckmp': '1',
        '_ga': 'GA1.2.111428201.1735840531',
        '_gid': 'GA1.2.910018870.1735840531',
        'login_ucid': '2000000461482148',
        'lianjia_token': '2.0010c4757546dcb03d01695c44cbab1454',
        'lianjia_token_secure': '2.0010c4757546dcb03d01695c44cbab1454',
        'security_ticket': 'YufBa0keSgogI81KS5C6XEe4onwUCuhlgeKn15MqO106MTd3a11p/2EFOC0N+g2pTvx25jjPNXyB1MF61qQQ6bluYyk3Z5XbJE0m+9CpgKfDArEhzsLMcI8i+rs0oIcdTOAFz65qnTZgtGtu5YjYkqZqB50jst9aC45JTZHPar0=',
        '_ga_KJTRWRHDL1': 'GS1.2.1735840532.1.1.1735840677.0.0.0',
        '_ga_QJN1VP0CMS': 'GS1.2.1735840532.1.1.1735840678.0.0.0',
        'select_city': '440100',
        'lianjia_ssid': '70de14f1-7262-4cfb-88ad-32691a896181',
        '_qzja': '1.1207660210.1735840689385.1735840689385.1735840689385.1735840689385.1735840689385.0.0.0.1.1',
        '_qzjc': '1',
        '_qzjto': '1.1.0',
        '_jzqb': '1.3.10.1735840522.1',
        'Hm_lpvt_46bf127ac9b856df503ec2dbf942b67e': '1735840690',
        '_qzjb': '1.1735840689385.1.0.0.0',
        'GUARANTEE_POPUP_SHOW': 'true',
        '_ga_654P0WDKYN': 'GS1.2.1735840701.1.0.1735840701.0.0.0',
        'GUARANTEE_BANNER_SHOW': 'true',
        'hip': 'GP3FTetgD0yXzMxyxN7_6EJmMtRegbnwrYKbZwH6JNwWVlZir6Uz6yZG81JHxaNFRFtFU9f6NRmAeCbxm75N2VyZUf7ew1pwmSlO0z_5onGuIgzpiuM9rmpZgaXOvPiXq4uWWJfvTvVtXuTO2tKZW4JPUZzuihnEcYhs0mFDAqk18CymMnbmz08VfQ%3D%3D',
        'srcid': 'eyJ0Ijoie1wiZGF0YVwiOlwiZWQwYjFkNTlhYTYyMWY2ZDBmMjUyNzJjNjNkZWVhZjY4ZDAyOGJlNmQ4NjMzNjUxNmFkOWZmOGI2ZTY5NWQzYWQ4ZGZkYzI5OTI5OWEwY2Q3YzFkYWM1YTM2MDZiZDliMWQ4NjNhYjA4MDNiNWIwYTUwNjhmZWE4MWFhZWI5ZTM3ZmU1Y2NlMzE3NzBkN2JjNmZmMGZmN2IyMDhlNmVmMzkzYTk4YTgxY2VlOTkyNWU0ZjMxZGEzMDA0MzNlNzY4YzAzMDZiMTViMDEyMGQ4OTk5NTIyMDY3MzkxMGEwZjIyODIyMjFmZGZhNDAzZjlmMDg2ZTlkNzE0OTZkZGRlMVwiLFwia2V5X2lkXCI6XCIxXCIsXCJzaWduXCI6XCI3NjFlMTAyMlwifSIsInIiOiJodHRwczovL2d6LmxpYW5qaWEuY29tL3p1ZmFuZy9yY28yMS8iLCJvcyI6IndlYiIsInYiOiIwLjEifQ==',
    }

    try:
        response = requests.get(
            cookies=cookies,
            url=url, 
            headers=headers, 
            timeout=10,
            proxies=get_proxy()
        )
        response.encoding = 'utf-8'
        return response.text
    except Exception as e:
        print(f"请求失败: {str(e)}")
        time.sleep(random.uniform(3, 5))
        return get_html(url, headers)

def categorise(details: list) -> dict:
    """将房屋细节 list 转化为 dict"""
    features = {
        'configuration': ['室', '厅'],
        'area': ['平米'],
        'towards': ['东', '南', '西', '北'],
        'decorate': ['精装', '简装', '毛坯'],
        'storey': ['层'],
        'period': ['年'],
        'categorie': ['板塔结合', '板楼', '塔楼'] 
    }
    res = {}
    for detail in details:
        for key, values in features.items():
            for value in values:
                if value in detail:
                    res[key] = detail
    return res

def extract(html_code):
    """将 html 中的关键信息解析并存入字典"""
    try:
        root = etree.HTML(html_code)
    except Exception:
        return None
    li_list = root.xpath('//ul[@class="sellListContent"]/li')
    if not li_list:
        # print(html_code)
        return None

    infos = []
    for li in li_list:
        try:
            # 获取标题
            title = li.xpath('./div[@class="info clear"]/div[@class="title"]/a/text()')
            title = title[0] if title else None

            # 获取地址
            location = li.xpath('./div[@class="info clear"]/div[@class="flood"]/div[@class="positionInfo"]/a/text()')
            location = ', '.join(location) if location else None

            # 获取房屋细节
            details = li.xpath('./div[@class="info clear"]/div[@class="address"]/div/text()')
            details = details[0].split(' | ') if details else None

            # 获取总价
            total_price = li.xpath('./div[@class="info clear"]/div[@class="priceInfo"]/div/span/text()')
            total_price = total_price[0] + ' 万' if total_price else None

            # 获取单价
            unit_price = li.xpath('./div[@class="info clear"]/div[@class="priceInfo"]/div[@class="unitPrice"]/@data-price')
            unit_price = unit_price[0] + ' 元' if unit_price else None

            # 获取图片 url
            image_url = li.xpath('./a[@class="noresultRecommend img LOGCLICKDATA"]/img[@class="lj-lazy"]/@data-original')
            image_url = image_url[0] if image_url else None
            
            # 获取跳转链接
            jump_link = li.xpath('./div[@class="info clear"]/div[@class="title"]/a/@href')
            jump_link = jump_link[0] if jump_link else None

            infos.append({
                'title': title,
                'location': location,
                'details': categorise(details) if details else {},
                'price': {
                    'total_price': total_price,
                    'unit_price': unit_price 
                },
                'image': image_url,
                'link': jump_link
            })
        except Exception as e:
            print(f"解析单条数据时出错: {str(e)}")
            continue
            
    return infos

def filtrate(data: str) -> str:
    """过滤非 GBK 编码字符"""
    result = ''
    for char in data:
        try:
            char.encode('GBK')
            result += char
        except UnicodeEncodeError:
            continue
    return result

def local_image(url: str) -> str:
    """将图片保存到本地, 返回本地图片地址"""
    headers = {
        'User-Agent': random.choice(USER_AGENTS),
        'Referer': f'https://{city}.lianjia.com/ershoufang/'
    }
    try:
        response = requests.get(url=url, headers=headers, timeout=3)
        match = re.search(r'https://image1\.ljcdn\.com/110000-inspection/(.+?)\.\d+x\d+\.jpg$', url)
        if match:
            file_name = match.group(1)
            file_path = os.path.join('..', 'result', 'image', file_name)
            with open(file_path, 'wb') as file:
                file.write(response.content)
            return os.path.abspath(file_path)
        else:
            return None
    except Exception:
        time.sleep(random.random())
        return local_image(url)

def init_csv_file(city_chinese: str, left: int, right: int):
    """初始化CSV文件"""
    if not os.path.exists(INFORMATION_PATH):
        os.makedirs(INFORMATION_PATH)
    
    file_path = f'{INFORMATION_PATH}/{city_chinese}_{left}-{right}.csv'
    try:
        # 使用 utf-8-sig 编码（带BOM），确保Excel正确识别中文
        with open(file_path, 'w', encoding='utf-8-sig', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['标题', '地址', '户型', '面积', '朝向', '装修情况', 
                           '层数', '建造时间', '楼型', '总价', '每平米单价', '图片', '详情链接'])
        return file_path
    except Exception as e:
        print(f"创建CSV文件失败: {str(e)}")
        raise

def save_to_csv(file_path: str, info_list: list):
    """将数据追加保存到CSV文件"""
    if not info_list:
        print("没有数据需要保存")
        return
        
    rows = []
    error_count = 0
    
    for info in info_list:
        try:
            line = [None] * 13
            # 处理标题和地址
            for i, key in enumerate(['title', 'location']):
                if key in info:
                    line[i] = str(info[key]) if info[key] is not None else None
            # 处理房屋详情
            for i, key in enumerate(['configuration', 'area', 'towards', 'decorate', 'storey', 'period', 'categorie']):
                if key in info['details']:
                    line[i + 2] = str(info['details'][key]) if info['details'][key] is not None else None
            # 处理价格信息
            for i, key in enumerate(['total_price', 'unit_price']):
                if key in info['price']:
                    line[i + 9] = str(info['price'][key]) if info['price'][key] is not None else None
            # 处理图片和链接
            for i, key in enumerate(['image', 'link']):
                if key in info:
                    line[i + 11] = str(info[key]) if info[key] is not None else None
            
            rows.append(line)
            
        except Exception as e:
            print(f"处理单条数据时出错: {str(e)}")
            error_count += 1
            if error_count > 5:
                print("错误次数过多，停止处理")
                break
            continue

    if not rows:
        print("没有有效数据需要保存")
        return

    try:
        # 使用 utf-8-sig 编码保存
        with open(file_path, 'a', encoding='utf-8-sig', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(rows)
        print(f"成功保存 {len(rows)} 条数据")
            
    except Exception as e:
        print(f"批量保存失败，尝试逐行保存: {str(e)}")
        success_count = 0
        
        try:
            with open(file_path, 'a', encoding='utf-8-sig', newline='') as file:
                writer = csv.writer(file)
                for row in rows:
                    try:
                        writer.writerow(row)
                        success_count += 1
                    except Exception as e:
                        print(f"跳过一条无法保存的数据")
                        continue
            print(f"逐行保存完成，成功保存 {success_count}/{len(rows)} 条数据")
        except Exception as e:
            print(f"保存过程出现严重错误: {str(e)}")

def get_urls(city: str, page: int) -> list:
    """生成不同排序方式的URL列表"""
    return [
        f'https://{city}.lianjia.com/zufang/pg{page}/',      # 默认排序
        f'https://{city}.lianjia.com/zufang/pg{page}rco11/',  # 最新发布
        f'https://{city}.lianjia.com/zufang/pg{page}rco21/',  # 价格由低到高
        f'https://{city}.lianjia.com/zufang/pg{page}rco31/'   # 带看最多
    ]

def crawl_city(city_chinese: str, left: int, right: int):
    """爬取单个城市的数据"""
    if city_chinese not in CITY_CODE:
        print(f'链家暂未提供{city_chinese}相关信息.')
        return False
        
    city = CITY_CODE[city_chinese]
    batch_size = 20  # 每20页为一批
    current_batch = []
    
    for page in range(left, right + 1):
        urls = get_urls(city, page)
        page_infos = []

        for url in urls:
            headers = {
                'User-Agent': random.choice(USER_AGENTS),
                'Referer': f'https://{city}.lianjia.com/ershoufang/',
            }
            info = None
            while not info:
                html_code = get_html(url, headers)
                if html_code:
                    info = extract(html_code)
                if not info:
                    print(f"解析失败，等待后重试...")
                    time.sleep(random.uniform(3, 5))

            page_infos.extend(info)
            print(f"完成抓取: {url}")
            time.sleep(random.uniform(5, 8))

        current_batch.extend(page_infos)
        print(f'{city_chinese} 页面 {page} 的所有排序方式均已完成.')

        # 当达到batch_size或是最后一页时，保存当前批次数据
        batch_number = (page - left) // batch_size + 1
        if len(current_batch) > 0 and (page % batch_size == 0 or page == right):
            batch_start = left + (batch_number - 1) * batch_size
            batch_end = min(batch_start + batch_size - 1, right)

            # 为当前批次创建新的CSV文件
            csv_file_path = init_csv_file(city_chinese, batch_start, batch_end)
            save_to_csv(csv_file_path, current_batch)
            print(f'已保存第 {batch_start}-{batch_end} 页数据到新文件')

            # 清空当前批次数据
            current_batch = []

    return True


if __name__ == '__main__':
    # 设置要爬取的城市和页面范围
    cities = ['广州', '重庆']
    page_ranges = {
        # '北京': (1, 100),
        # '上海': (1, 100),
        '广州': (9, 100),
        '深圳': (3, 8),
        '重庆': (6, 100)
    }

    # 记录成功和失败的城市
    success_cities = []
    failed_cities = []
    
    # 依次爬取每个城市
    for city in cities:
        print(f"\n开始爬取 {city} 的数据...")
        left, right = page_ranges[city]
        if crawl_city(city, left, right):
            success_cities.append(city)
            print(f"{city} 数据爬取成功!")
        else:
            failed_cities.append(city)
            print(f"{city} 数据爬取失败!")
        
        # 城市之间添加较长的延时
        if city != cities[-1]:
            delay = random.uniform(30, 60)
            print(f"等待 {int(delay)} 秒后继续下一个城市...")
            time.sleep(delay)
    
    # 输出爬取结果统计
    print("\n爬取完成!")
    print(f"成功爬取的城市: {', '.join(success_cities)}")
    if failed_cities:
        print(f"爬取失败的城市: {', '.join(failed_cities)}")