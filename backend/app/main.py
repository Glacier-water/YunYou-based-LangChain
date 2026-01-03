import json

test = """```json
{
  "city": "西安",
  "start_date": "2025-12-30",
  "end_date": "2026-01-01",
  "days": [
    {
      "date": "2025-12-30",
      "day_index": 0,
      "description": "第一天：抵达西安，游览市中心地标与博物馆，感受古城历史底蕴。天气寒冷，注意防寒保暖。",
      "transportation": "公共交通（地铁、公交）",
      "accommodation": "经济型酒店",
      "hotel": {
        "name": "西安华庭宾馆(西安火车站店)",
        "address": "建设巷5号(火车站东六路与东七路之间)",
        "location": {
          "longitude": 108.964778,
          "latitude": 34.272845
        },
        "price_range": "120-200元",
        "rating": "4.4",
        "distance": "距离钟楼约3公里，地铁2号线可达",
        "type": "经济型宾馆",
        "estimated_cost": 160
      },
      "attractions": [
        {
          "name": "陕西历史博物馆",
          "address": "陕西省西安市雁塔区小寨东路91号",
          "location": {
            "longitude": 108.954155,
            "latitude": 34.224289
          },
          "visit_duration": 180,
          "description": "中国第一座大型现代化国家级博物馆，馆藏文物上起远古人类初始阶段，下至1840年前社会生活中的各类器物，时间跨度长达一百多万年。是了解陕西乃至中华文明 的重要窗口。",
          "category": "博物馆",
          "ticket_price": 0
        },
        {
          "name": "西安城墙",
          "address": "陕西省西安市碑林区南大街2号",
          "location": {
            "longitude": 108.943067,
            "latitude": 34.258989
          },
          "visit_duration": 120,
          "description": "中国现存规模最大、保存最完整的古代城垣。可以步行或骑行在城墙上，俯瞰古城内外风光，感受历史的厚重。",
          "category": "历史遗迹",
          "ticket_price": 54
        },
        {
          "name": "钟楼",
          "address": "陕西省西安市碑林区东大街与西大街交汇处",
          "location": {
            "longitude": 108.947483,
            "latitude": 34.261498
          },
          "visit_duration": 60,
          "description": "西安市的中心地标，建于明洪武年间，是中国现存钟楼中形制最大、保存最完整的一座。夜晚灯光璀璨，是拍照打卡的好地方。",
          "category": "历史建筑",
          "ticket_price": 30
        }
      ],
      "meals": [
        {
          "type": "breakfast",
          "name": "酒店附近早餐店",
          "description": "在酒店附近品尝西安特色早餐，如肉夹馍、胡辣汤，开启元气一天。",
          "estimated_cost": 20
        },
        {
          "type": "lunch",
          "name": "博物馆附近面馆",
          "description": "游览博物馆后，在附近找一家面馆，品尝陕西特色面食，如油泼面、臊子面。",
          "estimated_cost": 35
        },
        {
          "type": "dinner",
          "name": "回民街美食",
          "description": "前往著名的回民街，品尝羊肉泡馍、灌汤包子、甑糕、红柳烤肉等丰富多样的西安特色小吃。",
          "estimated_cost": 60
        }
      ]
    },
    {
      "date": "2025-12-31",
      "day_index": 1,
      "description": "第二天：探访世界奇迹兵马俑，下午返回市区参观碑林博物馆。全天户外活动较多，务必穿戴厚实。",
      "transportation": "公共交通（地铁+旅游专线公交）",
      "accommodation": "经济型酒店",
      "hotel": {
        "name": "西安金花快捷酒店(东二环通化门地铁站店)",
        "address": "金花北路207号(近通化门地铁站、西京医院)",
        "location": {
          "longitude": 108.995921,
          "latitude": 34.273850
        },
        "price_range": "150-250元",
        "rating": "4.9",
        "distance": "距离地铁站近，交通便利，方便前往火车站乘坐旅游专线",
        "type": "经济型快捷酒店",
        "estimated_cost": 200
      },
      "attractions": [
        {
          "name": "秦始皇兵马俑博物馆",
          "address": "陕西省西安市临潼区秦陵北路",
          "location": {
            "longitude": 109.273188,
            "latitude": 34.385292
          },
          "visit_duration": 240,
          "description": "世界文化遗产，被誉为“世界第八大奇迹”。是秦始皇陵的陪葬坑，展示了规模宏大、栩栩如生的陶俑军阵，是了解秦代军事、文化和艺术成就的绝佳之地。",
          "category": "博物馆/历史遗迹",
          "ticket_price": 120
        },
        {
          "name": "碑林博物馆",
          "address": "陕西省西安市碑林区三学街15号",
          "location": {
            "longitude": 108.951622,
            "latitude": 34.257844
          },
          "visit_duration": 120,
          "description": "以收藏、陈列和研究历代碑刻、墓志及石刻造像为主的艺术博物馆。馆藏从汉到清的名家碑刻，是书法爱好者的圣地。",
          "category": "博物馆",
          "ticket_price": 65
        }
      ],
      "meals": [
        {
          "type": "breakfast",
          "name": "酒店自助早餐",
          "description": "在快捷酒店享用自助早餐，补充能量，为长途游览兵马俑做好准备。",
          "estimated_cost": 25
        },
        {
          "type": "lunch",
          "name": "兵马俑景区附近餐厅",
          "description": "在兵马俑博物馆景区附近解决午餐，可选择当地农家菜或快餐。",
          "estimated_cost": 40
        },
        {
          "type": "dinner",
          "name": "东新街夜市",
          "description": "返回市区后，前往东新街夜市，品尝西安地道夜市美食，如烩菜、烤肉、砂锅等。",
          "estimated_cost": 55
        }
      ]
    },
    {
      "date": "2026-01-01",
      "day_index": 2,
      "description": "第三天：游览大雁塔文化景区，参观西安博物院，感受盛唐气象与城市历史。行程相对轻松，为返程做准备。",
      "transportation": "公共交通（地铁）",
      "accommodation": "经济型酒店",
      "hotel": {
        "name": "背包十年青年旅舍(西安钟楼店)",
        "address": "北大巷2号金钟大厦B座F2层",
        "location": {
          "longitude": 108.947547,
          "latitude": 34.261267
        },
        "price_range": "50-100元",
        "rating": "4.7",
        "distance": "位于市中心，靠近钟楼和地铁站，交通极其便利。",
        "type": "青年旅舍",
        "estimated_cost": 80
      },
      "attractions": [
        {
          "name": "大雁塔",
          "address": "陕西省西安市雁塔区雁塔路",
          "location": {
            "longitude": 108.964766,
            "latitude": 34.219836
          },
          "visit_duration": 120,
          "description": "唐代玄奘法师为保存由天竺经丝绸之路带回长安的经卷佛像而主持修建的佛塔，是现存最早、规模最大的唐代四方楼阁式砖塔，也是古都西安的象征。",
          "category": "历史建筑/文化地标",
          "ticket_price": 40
        },
        {
          "name": "西安博物院",
          "address": "陕西省西安市碑林区友谊西路72号",
          "location": {
            "longitude": 108.941944,
            "latitude": 34.245
          },
          "visit_duration": 150,
          "description": "集博物馆、名胜古迹、城市园林为一体的综合性博物馆。以展示西安城市发展史和都城变迁史为主，馆藏文物丰富，其中小雁塔（荐福寺塔）是其重要组成部分。",
          "category": "博物馆",
          "ticket_price": 0
        },
        {
          "name": "鼓楼",
          "address": "陕西省西安市莲湖区北院门74号",
          "location": {
            "longitude": 108.946461,
            "latitude": 34.261863
          },
          "visit_duration": 60,
          "description": "与钟楼相望，是古代报时建筑。楼内陈列有古代鼓乐器和明清家具，每天有编钟鼓乐表演。登楼可俯瞰回民街街景。",
          "category": "历史建筑",
          "ticket_price": 30
        }
      ],
      "meals": [
        {
          "type": "breakfast",
          "name": "旅舍附近早点摊",
          "description": "在青年旅舍附近的早点摊，体验本地人的早餐，如菜夹馍、豆浆油条。",
          "estimated_cost": 15
        },
        {
          "type": "lunch",
          "name": "大雁塔周边餐厅",
          "description": "在大雁塔南广场或大唐不夜城周边，选择一家陕菜馆，品尝葫芦鸡、biangbiang面等经典菜肴。",
          "estimated_cost": 50
        },
        {
          "type": "dinner",
          "name": "永兴坊美食",
          "description": "前往永兴坊非遗美食文化街区，品尝陕西各地特色小吃，如子长煎饼、柞水洋芋糍粑等，并体验“摔碗酒”文化。",
          "estimated_cost": 65
        }
      ]
    }
  ],
  "weather_info": [
    {
      "date": "2025-12-30",
      "day_weather": "晴",
      "night_weather": "晴",
      "day_temp": -10,
      "night_temp": -22,
      "wind_direction": "西南风",
      "wind_power": "1-3级"
    },
    {
      "date": "2025-12-31",
      "day_weather": "晴",
      "night_weather": "多云",
      "day_temp": -7,
      "night_temp": -20,
      "wind_direction": "西风",
      "wind_power": "4级"
    },
    {
      "date": "2026-01-01",
      "day_weather": "多云",
      "night_weather": "多云",
      "day_temp": -7,
      "night_temp": -19,
      "wind_direction": "西风",
      "wind_power": "4级"
    }
  ],
  "overall_suggestions": "1. **防寒保暖**：行程期间西安气温极低（-7°C至-22°C），务必穿戴加厚羽绒服、帽子、围巾、手套和防滑保暖的鞋子。室内外温差大，注意适时增减衣物。\n2. **交通提示**：主要依靠地铁和公交，提前下载“西安地铁”APP或准备零钱。前往兵马俑可在地铁“纺织城站”换乘306路（游5）旅游专线。\n3. **博物馆预约**：陕西历史博物馆、西安博物院免 费但需实名预约，请务必提前在官方渠道预约。秦始皇兵马俑博物馆门票建议提前在线购买。\n4. **美食探索**：回民街、永兴坊、东新街是三大美食聚集地，可分散体验。注意饮食卫生，适量品尝。\n5. **行程节奏**：考虑到严寒天气，每天安排2-3个景点，留足室内游览和休息时间。第二天兵马俑行程较远，需早起。",
  "budget": {
    "total_attractions": 339,
    "total_hotels": 440,
    "total_meals": 365,
    "total_transportation": 150,
    "total": 1294
  }
}
```"""

def parse_response(response:str):
    """
    解析agent的json格式响应,转换为标准的数据模型
    :param response:Agent的响应
    :param request: 用户请求
    :return:
        旅行计划
    """
    try:
        # 尝试从响应中提取JSON
        # 查找JSON代码块
        if "```json" in response:
            json_start = response.find("```json") + 7
            json_end = response.find("```", json_start)
            json_str = response[json_start:json_end].strip()
        elif "```" in response:
            json_start = response.find("```") + 3
            json_end = response.find("```", json_start)
            json_str = response[json_start:json_end].strip()
        elif "{" in response and "}" in response:
            # 直接查找JSON对象
            json_start = response.find("{")
            json_end = response.rfind("}") + 1
            json_str = response[json_start:json_end]
        else:
            raise ValueError("响应中未找到JSON数据")

        # 解析json
        data = json.loads(json_str)
        return data
    except Exception as e:
        print(f"解析响应失败: {str(e)}")
        print("使用备用方案生成计划")

response = parse_response(test)