# ========================================
# 药不能停 - 数据库模块
# ========================================

from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, DateTime, Date, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime, date, timedelta
import os

# ========================================
# 数据库配置
# ========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "unstoppable_drugs.db")

engine = create_engine(f"sqlite:///{DATABASE_PATH}", echo=False)
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)


# ========================================
# 数据模型
# ========================================

class User(Base):
    """用户信息"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nickname = Column(String(50), default="")
    gender = Column(String(10), default="")
    birth_date = Column(Date, nullable=True)
    height = Column(Float, default=0)
    weight = Column(Float, default=0)
    avatar = Column(String(200), default="")
    is_onboarded = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)


class DrugLibrary(Base):
    """药物库 - 预置药品数据"""
    __tablename__ = "drug_library"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)           # 通用名/药品名
    brand_name = Column(String(100), default="")         # 品牌名
    category = Column(String(30), default="medicine")    # 分类
    subcategory = Column(String(50), default="")         # 子分类
    common_dosage = Column(Float, default=0)             # 常用剂量
    dosage_unit = Column(String(20), default="mg")       # 剂量单位
    specification = Column(String(100), default="")      # 规格
    description = Column(Text, default="")               # 说明
    usage_count = Column(Integer, default=0)             # 使用次数


class Medication(Base):
    """用户服药计划"""
    __tablename__ = "medications"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    brand_name = Column(String(100), default="")
    category = Column(String(20), default="medicine")
    dosage = Column(Float, default=0)
    dosage_unit = Column(String(20), default="mg")
    frequency_per_day = Column(Integer, default=1)
    scheduled_times = Column(String(200), default="08:00")  # 逗号分隔的时间
    alarm_enabled = Column(Boolean, default=False)
    notes = Column(Text, default="")
    created_at = Column(DateTime, default=datetime.now)
    is_active = Column(Boolean, default=True)
    
    records = relationship("MedicationRecord", back_populates="medication")


class MedicationRecord(Base):
    """每日服药记录"""
    __tablename__ = "medication_records"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    medication_id = Column(Integer, ForeignKey("medications.id"), nullable=False)
    record_date = Column(Date, default=date.today)
    scheduled_time = Column(String(10))          # 计划时间 如 "08:00"
    taken_time = Column(DateTime, nullable=True) # 实际服用时间
    is_taken = Column(Boolean, default=False)
    notes = Column(Text, default="")
    created_at = Column(DateTime, default=datetime.now)
    
    medication = relationship("Medication", back_populates="records")


# ========================================
# 数据库初始化
# ========================================

def init_db():
    """初始化数据库"""
    Base.metadata.create_all(engine)
    
    session = get_session()
    try:
        # 初始化药物库
        if session.query(DrugLibrary).count() == 0:
            init_drug_library(session)
        
        # 确保有默认用户
        if not session.query(User).first():
            session.add(User(nickname="", is_onboarded=False))
            session.commit()
    finally:
        session.close()


def init_drug_library(session):
    """初始化预置药物库 - 扩充版"""
    drugs = [
        # ==================== 维生素类 ====================
        {"name": "维生素D3", "brand_name": "星鲨", "category": "vitamin", "subcategory": "脂溶性维生素", "common_dosage": 400, "dosage_unit": "IU", "specification": "400IU/粒"},
        {"name": "维生素D3", "brand_name": "悦而", "category": "vitamin", "subcategory": "脂溶性维生素", "common_dosage": 800, "dosage_unit": "IU", "specification": "800IU/粒"},
        {"name": "维生素D3", "brand_name": "Swisse", "category": "vitamin", "subcategory": "脂溶性维生素", "common_dosage": 1000, "dosage_unit": "IU", "specification": "1000IU/粒"},
        {"name": "维生素C", "brand_name": "养生堂", "category": "vitamin", "subcategory": "水溶性维生素", "common_dosage": 500, "dosage_unit": "mg", "specification": "500mg/片"},
        {"name": "维生素C", "brand_name": "力度伸", "category": "vitamin", "subcategory": "水溶性维生素", "common_dosage": 1000, "dosage_unit": "mg", "specification": "1000mg/片"},
        {"name": "维生素C泡腾片", "brand_name": "拜耳", "category": "vitamin", "subcategory": "水溶性维生素", "common_dosage": 1000, "dosage_unit": "mg", "specification": "1000mg/片"},
        {"name": "维生素B族", "brand_name": "汤臣倍健", "category": "vitamin", "subcategory": "B族维生素", "common_dosage": 1, "dosage_unit": "片", "specification": "复合配方"},
        {"name": "维生素B1", "brand_name": "", "category": "vitamin", "subcategory": "B族维生素", "common_dosage": 10, "dosage_unit": "mg", "specification": "10mg/片"},
        {"name": "维生素B2", "brand_name": "", "category": "vitamin", "subcategory": "B族维生素", "common_dosage": 5, "dosage_unit": "mg", "specification": "5mg/片"},
        {"name": "维生素B6", "brand_name": "", "category": "vitamin", "subcategory": "B族维生素", "common_dosage": 10, "dosage_unit": "mg", "specification": "10mg/片"},
        {"name": "维生素B12", "brand_name": "", "category": "vitamin", "subcategory": "B族维生素", "common_dosage": 500, "dosage_unit": "mcg", "specification": "500mcg/片"},
        {"name": "维生素E", "brand_name": "养生堂", "category": "vitamin", "subcategory": "脂溶性维生素", "common_dosage": 100, "dosage_unit": "IU", "specification": "天然VE"},
        {"name": "维生素A", "brand_name": "", "category": "vitamin", "subcategory": "脂溶性维生素", "common_dosage": 5000, "dosage_unit": "IU", "specification": "5000IU/粒"},
        {"name": "维生素K2", "brand_name": "", "category": "vitamin", "subcategory": "脂溶性维生素", "common_dosage": 100, "dosage_unit": "mcg", "specification": "MK-7"},
        {"name": "叶酸", "brand_name": "斯利安", "category": "vitamin", "subcategory": "B族维生素", "common_dosage": 400, "dosage_unit": "mcg", "specification": "400mcg/片"},
        {"name": "叶酸", "brand_name": "爱乐维", "category": "vitamin", "subcategory": "B族维生素", "common_dosage": 800, "dosage_unit": "mcg", "specification": "复合维生素"},
        {"name": "复合维生素", "brand_name": "善存", "category": "vitamin", "subcategory": "复合维生素", "common_dosage": 1, "dosage_unit": "片", "specification": "多维多矿"},
        {"name": "复合维生素", "brand_name": "21金维他", "category": "vitamin", "subcategory": "复合维生素", "common_dosage": 1, "dosage_unit": "片", "specification": "多维配方"},
        
        # ==================== 矿物质类 ====================
        {"name": "钙片", "brand_name": "钙尔奇", "category": "mineral", "subcategory": "钙剂", "common_dosage": 600, "dosage_unit": "mg", "specification": "碳酸钙D3"},
        {"name": "钙片", "brand_name": "朗迪", "category": "mineral", "subcategory": "钙剂", "common_dosage": 500, "dosage_unit": "mg", "specification": "碳酸钙D3"},
        {"name": "柠檬酸钙", "brand_name": "", "category": "mineral", "subcategory": "钙剂", "common_dosage": 315, "dosage_unit": "mg", "specification": "元素钙"},
        {"name": "镁", "brand_name": "Doctor's Best", "category": "mineral", "subcategory": "镁剂", "common_dosage": 200, "dosage_unit": "mg", "specification": "甘氨酸镁"},
        {"name": "镁", "brand_name": "NOW Foods", "category": "mineral", "subcategory": "镁剂", "common_dosage": 400, "dosage_unit": "mg", "specification": "氧化镁"},
        {"name": "锌", "brand_name": "汤臣倍健", "category": "mineral", "subcategory": "锌剂", "common_dosage": 15, "dosage_unit": "mg", "specification": "葡萄糖酸锌"},
        {"name": "铁剂", "brand_name": "力蜚能", "category": "mineral", "subcategory": "铁剂", "common_dosage": 100, "dosage_unit": "mg", "specification": "琥珀酸亚铁"},
        {"name": "硒", "brand_name": "", "category": "mineral", "subcategory": "硒剂", "common_dosage": 100, "dosage_unit": "mcg", "specification": "硒酵母"},
        {"name": "碘", "brand_name": "", "category": "mineral", "subcategory": "碘剂", "common_dosage": 150, "dosage_unit": "mcg", "specification": "碘化钾"},
        
        # ==================== 保健补剂 ====================
        {"name": "鱼油", "brand_name": "Nordic Naturals", "category": "supplement", "subcategory": "脂肪酸", "common_dosage": 1000, "dosage_unit": "mg", "specification": "Omega-3"},
        {"name": "鱼油", "brand_name": "汤臣倍健", "category": "supplement", "subcategory": "脂肪酸", "common_dosage": 1000, "dosage_unit": "mg", "specification": "深海鱼油"},
        {"name": "磷虾油", "brand_name": "", "category": "supplement", "subcategory": "脂肪酸", "common_dosage": 500, "dosage_unit": "mg", "specification": "南极磷虾"},
        {"name": "辅酶Q10", "brand_name": "健安喜GNC", "category": "supplement", "subcategory": "辅酶", "common_dosage": 100, "dosage_unit": "mg", "specification": "泛醌"},
        {"name": "辅酶Q10", "brand_name": "汤臣倍健", "category": "supplement", "subcategory": "辅酶", "common_dosage": 50, "dosage_unit": "mg", "specification": "软胶囊"},
        {"name": "益生菌", "brand_name": "合生元", "category": "supplement", "subcategory": "肠道健康", "common_dosage": 1, "dosage_unit": "袋", "specification": "益生菌粉"},
        {"name": "益生菌", "brand_name": "Life Space", "category": "supplement", "subcategory": "肠道健康", "common_dosage": 1, "dosage_unit": "粒", "specification": "成人益生菌"},
        {"name": "褪黑素", "brand_name": "", "category": "supplement", "subcategory": "睡眠", "common_dosage": 3, "dosage_unit": "mg", "specification": ""},
        {"name": "叶黄素", "brand_name": "博士伦", "category": "supplement", "subcategory": "眼部健康", "common_dosage": 20, "dosage_unit": "mg", "specification": "叶黄素酯"},
        {"name": "蓝莓叶黄素", "brand_name": "汤臣倍健", "category": "supplement", "subcategory": "眼部健康", "common_dosage": 1, "dosage_unit": "粒", "specification": "复合配方"},
        {"name": "胶原蛋白", "brand_name": "FANCL", "category": "supplement", "subcategory": "美容", "common_dosage": 1, "dosage_unit": "袋", "specification": "HTC胶原蛋白"},
        {"name": "胶原蛋白肽", "brand_name": "Swisse", "category": "supplement", "subcategory": "美容", "common_dosage": 5, "dosage_unit": "g", "specification": "水解胶原"},
        {"name": "蛋白粉", "brand_name": "Optimum Nutrition", "category": "supplement", "subcategory": "运动营养", "common_dosage": 30, "dosage_unit": "g", "specification": "乳清蛋白"},
        {"name": "蛋白粉", "brand_name": "汤臣倍健", "category": "supplement", "subcategory": "运动营养", "common_dosage": 10, "dosage_unit": "g", "specification": "植物蛋白"},
        {"name": "肌酸", "brand_name": "", "category": "supplement", "subcategory": "运动营养", "common_dosage": 5, "dosage_unit": "g", "specification": "一水肌酸"},
        {"name": "NMN", "brand_name": "", "category": "supplement", "subcategory": "抗衰老", "common_dosage": 250, "dosage_unit": "mg", "specification": "烟酰胺单核苷酸"},
        {"name": "白藜芦醇", "brand_name": "", "category": "supplement", "subcategory": "抗衰老", "common_dosage": 500, "dosage_unit": "mg", "specification": ""},
        {"name": "葡萄籽", "brand_name": "Swisse", "category": "supplement", "subcategory": "抗氧化", "common_dosage": 1, "dosage_unit": "粒", "specification": "原花青素"},
        {"name": "螺旋藻", "brand_name": "绿A", "category": "supplement", "subcategory": "营养补充", "common_dosage": 3, "dosage_unit": "g", "specification": ""},
        {"name": "氨糖", "brand_name": "Move Free", "category": "supplement", "subcategory": "关节健康", "common_dosage": 1500, "dosage_unit": "mg", "specification": "氨糖软骨素"},
        {"name": "软骨素", "brand_name": "", "category": "supplement", "subcategory": "关节健康", "common_dosage": 400, "dosage_unit": "mg", "specification": "硫酸软骨素"},
        {"name": "卵磷脂", "brand_name": "", "category": "supplement", "subcategory": "脑部健康", "common_dosage": 1200, "dosage_unit": "mg", "specification": "大豆卵磷脂"},
        {"name": "DHA藻油", "brand_name": "", "category": "supplement", "subcategory": "脑部健康", "common_dosage": 200, "dosage_unit": "mg", "specification": "植物DHA"},
        
        # ==================== 中成药 ====================
        {"name": "六味地黄丸", "brand_name": "同仁堂", "category": "chinese_medicine", "subcategory": "补益类", "common_dosage": 8, "dosage_unit": "粒", "specification": "浓缩丸"},
        {"name": "金匮肾气丸", "brand_name": "同仁堂", "category": "chinese_medicine", "subcategory": "补益类", "common_dosage": 8, "dosage_unit": "粒", "specification": "浓缩丸"},
        {"name": "逍遥丸", "brand_name": "同仁堂", "category": "chinese_medicine", "subcategory": "理气类", "common_dosage": 8, "dosage_unit": "粒", "specification": "浓缩丸"},
        {"name": "归脾丸", "brand_name": "同仁堂", "category": "chinese_medicine", "subcategory": "补益类", "common_dosage": 8, "dosage_unit": "粒", "specification": "浓缩丸"},
        {"name": "安神补脑液", "brand_name": "", "category": "chinese_medicine", "subcategory": "安神类", "common_dosage": 1, "dosage_unit": "支", "specification": "10ml/支"},
        {"name": "复方丹参滴丸", "brand_name": "天士力", "category": "chinese_medicine", "subcategory": "心脑血管", "common_dosage": 10, "dosage_unit": "粒", "specification": ""},
        {"name": "血府逐瘀丸", "brand_name": "", "category": "chinese_medicine", "subcategory": "活血化瘀", "common_dosage": 1, "dosage_unit": "袋", "specification": "6g/袋"},
        {"name": "龙胆泻肝丸", "brand_name": "", "category": "chinese_medicine", "subcategory": "清热类", "common_dosage": 6, "dosage_unit": "g", "specification": "水丸"},
        
        # ==================== 常用西药 - 心血管 ====================
        {"name": "阿司匹林肠溶片", "brand_name": "拜阿司匹灵", "category": "medicine", "subcategory": "抗血小板", "common_dosage": 100, "dosage_unit": "mg", "specification": "100mg/片"},
        {"name": "阿托伐他汀", "brand_name": "立普妥", "category": "medicine", "subcategory": "降脂药", "common_dosage": 20, "dosage_unit": "mg", "specification": "20mg/片"},
        {"name": "阿托伐他汀", "brand_name": "阿乐", "category": "medicine", "subcategory": "降脂药", "common_dosage": 10, "dosage_unit": "mg", "specification": "10mg/片"},
        {"name": "瑞舒伐他汀", "brand_name": "可定", "category": "medicine", "subcategory": "降脂药", "common_dosage": 10, "dosage_unit": "mg", "specification": "10mg/片"},
        {"name": "氨氯地平", "brand_name": "络活喜", "category": "medicine", "subcategory": "降压药", "common_dosage": 5, "dosage_unit": "mg", "specification": "5mg/片"},
        {"name": "硝苯地平控释片", "brand_name": "拜新同", "category": "medicine", "subcategory": "降压药", "common_dosage": 30, "dosage_unit": "mg", "specification": "30mg/片"},
        {"name": "缬沙坦", "brand_name": "代文", "category": "medicine", "subcategory": "降压药", "common_dosage": 80, "dosage_unit": "mg", "specification": "80mg/片"},
        {"name": "厄贝沙坦", "brand_name": "安博维", "category": "medicine", "subcategory": "降压药", "common_dosage": 150, "dosage_unit": "mg", "specification": "150mg/片"},
        {"name": "美托洛尔", "brand_name": "倍他乐克", "category": "medicine", "subcategory": "降压药", "common_dosage": 25, "dosage_unit": "mg", "specification": "缓释片"},
        {"name": "氯吡格雷", "brand_name": "波立维", "category": "medicine", "subcategory": "抗血小板", "common_dosage": 75, "dosage_unit": "mg", "specification": "75mg/片"},
        
        # ==================== 常用西药 - 糖尿病 ====================
        {"name": "二甲双胍", "brand_name": "格华止", "category": "medicine", "subcategory": "降糖药", "common_dosage": 500, "dosage_unit": "mg", "specification": "500mg/片"},
        {"name": "二甲双胍缓释片", "brand_name": "", "category": "medicine", "subcategory": "降糖药", "common_dosage": 500, "dosage_unit": "mg", "specification": "500mg/片"},
        {"name": "格列美脲", "brand_name": "亚莫利", "category": "medicine", "subcategory": "降糖药", "common_dosage": 2, "dosage_unit": "mg", "specification": "2mg/片"},
        {"name": "阿卡波糖", "brand_name": "拜唐苹", "category": "medicine", "subcategory": "降糖药", "common_dosage": 50, "dosage_unit": "mg", "specification": "50mg/片"},
        {"name": "西格列汀", "brand_name": "捷诺维", "category": "medicine", "subcategory": "降糖药", "common_dosage": 100, "dosage_unit": "mg", "specification": "100mg/片"},
        {"name": "达格列净", "brand_name": "安达唐", "category": "medicine", "subcategory": "降糖药", "common_dosage": 10, "dosage_unit": "mg", "specification": "SGLT2抑制剂"},
        
        # ==================== 常用西药 - 消化系统 ====================
        {"name": "奥美拉唑", "brand_name": "洛赛克", "category": "medicine", "subcategory": "胃药", "common_dosage": 20, "dosage_unit": "mg", "specification": "肠溶胶囊"},
        {"name": "雷贝拉唑", "brand_name": "波利特", "category": "medicine", "subcategory": "胃药", "common_dosage": 10, "dosage_unit": "mg", "specification": "肠溶片"},
        {"name": "艾司奥美拉唑", "brand_name": "耐信", "category": "medicine", "subcategory": "胃药", "common_dosage": 20, "dosage_unit": "mg", "specification": "肠溶片"},
        {"name": "莫沙必利", "brand_name": "加斯清", "category": "medicine", "subcategory": "胃药", "common_dosage": 5, "dosage_unit": "mg", "specification": "促胃动力"},
        {"name": "多潘立酮", "brand_name": "吗丁啉", "category": "medicine", "subcategory": "胃药", "common_dosage": 10, "dosage_unit": "mg", "specification": "10mg/片"},
        
        # ==================== 常用西药 - 解热镇痛 ====================
        {"name": "布洛芬", "brand_name": "芬必得", "category": "medicine", "subcategory": "解热镇痛", "common_dosage": 300, "dosage_unit": "mg", "specification": "缓释胶囊"},
        {"name": "布洛芬", "brand_name": "美林", "category": "medicine", "subcategory": "解热镇痛", "common_dosage": 100, "dosage_unit": "mg", "specification": "混悬液"},
        {"name": "对乙酰氨基酚", "brand_name": "泰诺林", "category": "medicine", "subcategory": "解热镇痛", "common_dosage": 500, "dosage_unit": "mg", "specification": "500mg/片"},
        {"name": "塞来昔布", "brand_name": "西乐葆", "category": "medicine", "subcategory": "解热镇痛", "common_dosage": 200, "dosage_unit": "mg", "specification": "COX-2抑制剂"},
        
        # ==================== 常用西药 - 抗过敏 ====================
        {"name": "氯雷他定", "brand_name": "开瑞坦", "category": "medicine", "subcategory": "抗过敏", "common_dosage": 10, "dosage_unit": "mg", "specification": "10mg/片"},
        {"name": "西替利嗪", "brand_name": "仙特明", "category": "medicine", "subcategory": "抗过敏", "common_dosage": 10, "dosage_unit": "mg", "specification": "10mg/片"},
        {"name": "氯雷他定糖浆", "brand_name": "", "category": "medicine", "subcategory": "抗过敏", "common_dosage": 5, "dosage_unit": "ml", "specification": "儿童用"},
        
        # ==================== 常用西药 - 甲状腺 ====================
        {"name": "左甲状腺素钠", "brand_name": "优甲乐", "category": "medicine", "subcategory": "甲状腺", "common_dosage": 50, "dosage_unit": "mcg", "specification": "50mcg/片"},
        {"name": "左甲状腺素钠", "brand_name": "雷替斯", "category": "medicine", "subcategory": "甲状腺", "common_dosage": 25, "dosage_unit": "mcg", "specification": "25mcg/片"},
        {"name": "甲巯咪唑", "brand_name": "赛治", "category": "medicine", "subcategory": "甲状腺", "common_dosage": 10, "dosage_unit": "mg", "specification": "抗甲亢"},
        
        # ==================== 常用西药 - 呼吸系统 ====================
        {"name": "孟鲁司特钠", "brand_name": "顺尔宁", "category": "medicine", "subcategory": "呼吸系统", "common_dosage": 10, "dosage_unit": "mg", "specification": "10mg/片"},
        {"name": "沙美特罗氟替卡松", "brand_name": "舒利迭", "category": "medicine", "subcategory": "呼吸系统", "common_dosage": 1, "dosage_unit": "吸", "specification": "吸入剂"},
        {"name": "布地奈德福莫特罗", "brand_name": "信必可", "category": "medicine", "subcategory": "呼吸系统", "common_dosage": 1, "dosage_unit": "吸", "specification": "吸入剂"},
        {"name": "氨溴索", "brand_name": "沐舒坦", "category": "medicine", "subcategory": "呼吸系统", "common_dosage": 30, "dosage_unit": "mg", "specification": "祛痰"},
        
        # ==================== 常用西药 - 精神神经 ====================
        {"name": "艾司西酞普兰", "brand_name": "来士普", "category": "medicine", "subcategory": "精神科", "common_dosage": 10, "dosage_unit": "mg", "specification": "抗抑郁"},
        {"name": "舍曲林", "brand_name": "左洛复", "category": "medicine", "subcategory": "精神科", "common_dosage": 50, "dosage_unit": "mg", "specification": "抗抑郁"},
        {"name": "阿普唑仑", "brand_name": "", "category": "medicine", "subcategory": "精神科", "common_dosage": 0.4, "dosage_unit": "mg", "specification": "抗焦虑"},
        {"name": "佐匹克隆", "brand_name": "忆梦返", "category": "medicine", "subcategory": "精神科", "common_dosage": 7.5, "dosage_unit": "mg", "specification": "助眠"},
        
        # ==================== 常用西药 - 抗生素 ====================
        {"name": "阿莫西林", "brand_name": "阿莫仙", "category": "medicine", "subcategory": "抗生素", "common_dosage": 500, "dosage_unit": "mg", "specification": "胶囊"},
        {"name": "头孢克肟", "brand_name": "世福素", "category": "medicine", "subcategory": "抗生素", "common_dosage": 100, "dosage_unit": "mg", "specification": "分散片"},
        {"name": "阿奇霉素", "brand_name": "希舒美", "category": "medicine", "subcategory": "抗生素", "common_dosage": 250, "dosage_unit": "mg", "specification": "片剂"},
        {"name": "左氧氟沙星", "brand_name": "可乐必妥", "category": "medicine", "subcategory": "抗生素", "common_dosage": 500, "dosage_unit": "mg", "specification": "片剂"},
    ]
    
    for drug in drugs:
        session.add(DrugLibrary(**drug))
    session.commit()


def get_session():
    """获取数据库会话"""
    return SessionLocal()


# ========================================
# 用户操作
# ========================================

def get_user():
    """获取当前用户"""
    session = get_session()
    try:
        return session.query(User).first()
    finally:
        session.close()


def update_user(**kwargs):
    """更新用户信息"""
    session = get_session()
    try:
        user = session.query(User).first()
        if user:
            for key, value in kwargs.items():
                if hasattr(user, key):
                    setattr(user, key, value)
            session.commit()
            return True
        return False
    finally:
        session.close()


def complete_onboarding(nickname, gender, birth_date, height, weight):
    """完成用户注册"""
    session = get_session()
    try:
        user = session.query(User).first()
        if user:
            user.nickname = nickname
            user.gender = gender
            user.birth_date = birth_date
            user.height = height
            user.weight = weight
            user.is_onboarded = True
            session.commit()
            return True
        return False
    finally:
        session.close()


# ========================================
# 药物库操作
# ========================================

def search_drugs(keyword="", limit=20):
    """搜索药物库"""
    session = get_session()
    try:
        query = session.query(DrugLibrary)
        if keyword:
            # 搜索药品名和品牌名
            query = query.filter(
                (DrugLibrary.name.like(f"%{keyword}%")) |
                (DrugLibrary.brand_name.like(f"%{keyword}%"))
            )
        return query.order_by(DrugLibrary.usage_count.desc()).limit(limit).all()
    finally:
        session.close()


def get_drug_by_id(drug_id):
    """根据ID获取药物"""
    session = get_session()
    try:
        return session.query(DrugLibrary).filter(DrugLibrary.id == drug_id).first()
    finally:
        session.close()


def get_drug_by_name(name):
    """根据名称获取药物"""
    session = get_session()
    try:
        return session.query(DrugLibrary).filter(DrugLibrary.name == name).first()
    finally:
        session.close()


def get_all_drug_names():
    """获取所有药物名称列表（用于下拉选择）"""
    session = get_session()
    try:
        drugs = session.query(DrugLibrary).order_by(DrugLibrary.usage_count.desc()).all()
        # 返回格式: "药品名 - 品牌 (规格)"
        result = []
        for d in drugs:
            if d.brand_name:
                display = f"{d.name} - {d.brand_name}"
            else:
                display = d.name
            if d.specification:
                display += f" ({d.specification})"
            result.append({"id": d.id, "display": display, "drug": d})
        return result
    finally:
        session.close()


def increment_drug_usage(drug_id):
    """增加药物使用次数"""
    session = get_session()
    try:
        drug = session.query(DrugLibrary).filter(DrugLibrary.id == drug_id).first()
        if drug:
            drug.usage_count += 1
            session.commit()
    finally:
        session.close()


# ========================================
# 服药计划操作
# ========================================

def add_medication(name, brand_name="", category="medicine", dosage=0, dosage_unit="mg",
                   frequency_per_day=1, scheduled_times="08:00",
                   alarm_enabled=False, notes=""):
    """添加服药计划"""
    session = get_session()
    try:
        medication = Medication(
            name=name,
            brand_name=brand_name,
            category=category,
            dosage=dosage,
            dosage_unit=dosage_unit,
            frequency_per_day=frequency_per_day,
            scheduled_times=scheduled_times,
            alarm_enabled=alarm_enabled,
            notes=notes
        )
        session.add(medication)
        session.commit()
        session.refresh(medication)
        return medication
    finally:
        session.close()


def get_all_medications(active_only=True):
    """获取所有服药计划"""
    session = get_session()
    try:
        query = session.query(Medication)
        if active_only:
            query = query.filter(Medication.is_active == True)
        return query.order_by(Medication.created_at.desc()).all()
    finally:
        session.close()


def get_medications_grouped_by_time():
    """获取按时间分组的服药计划"""
    session = get_session()
    try:
        medications = session.query(Medication).filter(Medication.is_active == True).all()
        
        # 按时间分组
        time_groups = {}
        for med in medications:
            times = med.scheduled_times.split(",") if med.scheduled_times else ["08:00"]
            for t in times:
                t = t.strip()
                if t not in time_groups:
                    time_groups[t] = []
                time_groups[t].append(med)
        
        # 按时间排序
        sorted_groups = dict(sorted(time_groups.items()))
        return sorted_groups
    finally:
        session.close()


def get_medication_by_id(medication_id):
    """根据ID获取服药计划"""
    session = get_session()
    try:
        return session.query(Medication).filter(Medication.id == medication_id).first()
    finally:
        session.close()


def update_medication(medication_id, **kwargs):
    """更新服药计划"""
    session = get_session()
    try:
        medication = session.query(Medication).filter(Medication.id == medication_id).first()
        if medication:
            for key, value in kwargs.items():
                if hasattr(medication, key):
                    setattr(medication, key, value)
            session.commit()
            return True
        return False
    finally:
        session.close()


def delete_medication(medication_id):
    """删除服药计划（软删除）"""
    session = get_session()
    try:
        medication = session.query(Medication).filter(Medication.id == medication_id).first()
        if medication:
            medication.is_active = False
            session.commit()
            return True
        return False
    finally:
        session.close()


# ========================================
# 服药记录操作
# ========================================

def generate_daily_records(target_date=None):
    """生成当日服药记录"""
    session = get_session()
    try:
        if target_date is None:
            target_date = date.today()
        
        medications = session.query(Medication).filter(Medication.is_active == True).all()
        
        created_count = 0
        for med in medications:
            times = med.scheduled_times.split(",") if med.scheduled_times else ["08:00"]
            
            for scheduled_time in times:
                scheduled_time = scheduled_time.strip()
                
                existing = session.query(MedicationRecord).filter(
                    MedicationRecord.medication_id == med.id,
                    MedicationRecord.record_date == target_date,
                    MedicationRecord.scheduled_time == scheduled_time
                ).first()
                
                if not existing:
                    record = MedicationRecord(
                        medication_id=med.id,
                        record_date=target_date,
                        scheduled_time=scheduled_time,
                        is_taken=False
                    )
                    session.add(record)
                    created_count += 1
        
        session.commit()
        return created_count
    finally:
        session.close()


def get_today_records():
    """获取今日服药记录"""
    session = get_session()
    try:
        today = date.today()
        return session.query(MedicationRecord).filter(
            MedicationRecord.record_date == today
        ).all()
    finally:
        session.close()


def get_today_batches():
    """
    获取今日服药批次
    返回: [(时间, [记录字典列表], 是否全部完成), ...]
    记录字典包含: id, medication_id, medication_name, dosage, dosage_unit, is_taken
    """
    session = get_session()
    try:
        today = date.today()
        records = session.query(MedicationRecord).filter(
            MedicationRecord.record_date == today
        ).all()
        
        # 获取所有药物信息
        med_ids = list(set(r.medication_id for r in records))
        medications = {m.id: m for m in session.query(Medication).filter(Medication.id.in_(med_ids)).all()}
        
        # 按时间分组
        batches = {}
        for record in records:
            t = record.scheduled_time or "08:00"
            if t not in batches:
                batches[t] = []
            
            med = medications.get(record.medication_id)
            record_dict = {
                "id": record.id,
                "medication_id": record.medication_id,
                "medication_name": med.name if med else "未知",
                "brand_name": med.brand_name if med else "",
                "dosage": med.dosage if med else 0,
                "dosage_unit": med.dosage_unit if med else "",
                "is_taken": record.is_taken,
                "scheduled_time": record.scheduled_time
            }
            batches[t].append(record_dict)
        
        # 转换为列表并排序
        result = []
        for time_str in sorted(batches.keys()):
            records_list = batches[time_str]
            all_taken = all(r["is_taken"] for r in records_list)
            result.append((time_str, records_list, all_taken))
        
        return result
    finally:
        session.close()


def get_today_status():
    """获取今日服药状态"""
    session = get_session()
    try:
        today = date.today()
        records = session.query(MedicationRecord).filter(
            MedicationRecord.record_date == today
        ).all()
        
        total = len(records)
        taken = sum(1 for r in records if r.is_taken)
        pending = total - taken
        
        return total, taken, pending
    finally:
        session.close()


def get_next_batch():
    """
    获取下一个待服药批次
    返回: (时间字符串, [记录字典列表]) 或 (None, [])
    """
    batches = get_today_batches()
    for time_str, records, all_taken in batches:
        if not all_taken:
            return time_str, records
    return None, []


def mark_batch_taken(time_str):
    """标记某个时间批次的所有药物为已服用"""
    session = get_session()
    try:
        today = date.today()
        records = session.query(MedicationRecord).filter(
            MedicationRecord.record_date == today,
            MedicationRecord.scheduled_time == time_str,
            MedicationRecord.is_taken == False
        ).all()
        
        now = datetime.now()
        for record in records:
            record.is_taken = True
            record.taken_time = now
        
        session.commit()
        return len(records)
    finally:
        session.close()


def mark_all_taken():
    """标记今日所有药物已服用"""
    session = get_session()
    try:
        today = date.today()
        records = session.query(MedicationRecord).filter(
            MedicationRecord.record_date == today,
            MedicationRecord.is_taken == False
        ).all()
        
        now = datetime.now()
        for record in records:
            record.is_taken = True
            record.taken_time = now
        
        session.commit()
        return len(records)
    finally:
        session.close()


def mark_medication_taken(record_id):
    """标记单个药物已服用"""
    session = get_session()
    try:
        record = session.query(MedicationRecord).filter(MedicationRecord.id == record_id).first()
        if record:
            record.is_taken = True
            record.taken_time = datetime.now()
            session.commit()
            return True
        return False
    finally:
        session.close()


def get_recent_scheduled_time():
    """获取最近使用的服用时间"""
    session = get_session()
    try:
        med = session.query(Medication).filter(
            Medication.is_active == True
        ).order_by(Medication.created_at.desc()).first()
        
        if med and med.scheduled_times:
            return med.scheduled_times.split(",")[0].strip()
        return "08:00"
    finally:
        session.close()


def get_statistics(days=30):
    """获取服药统计"""
    session = get_session()
    try:
        start_date = date.today() - timedelta(days=days)
        
        records = session.query(MedicationRecord).filter(
            MedicationRecord.record_date >= start_date
        ).all()
        
        total_records = len(records)
        taken_records = sum(1 for r in records if r.is_taken)
        
        compliance_rate = (taken_records / total_records * 100) if total_records > 0 else 0
        
        return {
            "total_records": total_records,
            "taken_records": taken_records,
            "missed_records": total_records - taken_records,
            "compliance_rate": round(compliance_rate, 1),
            "days_analyzed": days
        }
    finally:
        session.close()


# ========================================
# 初始化
# ========================================

if __name__ == "__main__":
    init_db()
    print("[OK] Database initialized!")
