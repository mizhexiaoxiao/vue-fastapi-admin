from app.core.crud import CRUDBase
from app.models.admin import City
from app.schemas.cities import CityCreate, CityUpdate


class CityController(CRUDBase[City, CityCreate, CityUpdate]):
    def __init__(self):
        super().__init__(model=City)
    
    async def get_cities(self):
        # 返回中国城市列表
        return [
            {
                "value": "beijing",
                "label": "北京市",
                "children": [
                    {"value": "beijing", "label": "北京市"}
                ]
            },
            {
                "value": "shanghai",
                "label": "上海市",
                "children": [
                    {"value": "shanghai", "label": "上海市"}
                ]
            },
            {
                "value": "guangdong",
                "label": "广东省",
                "children": [
                    {"value": "guangzhou", "label": "广州市"},
                    {"value": "shenzhen", "label": "深圳市"},
                    {"value": "zhuhai", "label": "珠海市"}
                ]
            },
            {
                "value": "jiangsu",
                "label": "江苏省",
                "children": [
                    {"value": "nanjing", "label": "南京市"},
                    {"value": "suzhou", "label": "苏州市"},
                    {"value": "wuxi", "label": "无锡市"}
                ]
            }
            # 可以继续添加更多省份和城市
        ]


city_controller = CityController()