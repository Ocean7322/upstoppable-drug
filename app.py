# ========================================
# 药不能停 - 主应用
# ========================================
# 移动端风格服药提醒应用
# 运行: python -m streamlit run app.py
# ========================================

import streamlit as st
from datetime import datetime, date, time
import pandas as pd

from database import (
    init_db,
    get_user,
    update_user,
    complete_onboarding,
    search_drugs,
    get_drug_by_id,
    get_all_drug_names,
    add_medication,
    get_all_medications,
    get_medications_grouped_by_time,
    delete_medication,
    update_medication,
    generate_daily_records,
    get_today_records,
    get_today_batches,
    get_today_status,
    get_next_batch,
    mark_batch_taken,
    mark_all_taken,
    mark_medication_taken,
    get_recent_scheduled_time,
    get_statistics,
    get_session,
    Medication,
    MedicationRecord,
    User,
    increment_drug_usage
)

# ========================================
# 页面配置
# ========================================

st.set_page_config(
    page_title="药不能停",
    page_icon="💊",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ========================================
# CSS样式 - 现代化移动端设计
# ========================================

st.markdown("""
<style>
    /* 隐藏默认元素 */
    #MainMenu, footer, header, .stDeployButton {display: none !important;}
    
    /* 全局样式 */
    .main .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }
    
    /* 深色主题背景 */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    }
    
    /* 顶部导航栏 */
    .top-bar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 16px 20px;
        background: rgba(255,255,255,0.03);
        border-bottom: 1px solid rgba(255,255,255,0.08);
    }
    
    .top-bar-btn {
        width: 40px;
        height: 40px;
        border-radius: 12px;
        background: rgba(255,255,255,0.1);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
        cursor: pointer;
        transition: all 0.2s;
    }
    
    .top-bar-btn:hover {
        background: rgba(255,255,255,0.2);
        transform: scale(1.05);
    }
    
    .top-bar-title {
        color: #fff;
        font-size: 1.1rem;
        font-weight: 600;
        letter-spacing: 1px;
    }
    
    /* 主内容区 */
    .main-content {
        padding: 20px;
        min-height: 60vh;
        display: flex;
        flex-direction: column;
        align-items: center;
    }
    
    /* 中心大按钮 */
    .center-btn {
        width: 220px;
        height: 220px;
        border-radius: 50%;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 20px 60px rgba(0,0,0,0.4);
        position: relative;
        overflow: hidden;
    }
    
    .center-btn::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(45deg, transparent, rgba(255,255,255,0.1), transparent);
        transform: rotate(45deg);
        animation: shine 3s infinite;
    }
    
    @keyframes shine {
        0% { transform: translateX(-100%) rotate(45deg); }
        100% { transform: translateX(100%) rotate(45deg); }
    }
    
    .center-btn:hover {
        transform: scale(1.05);
        box-shadow: 0 25px 70px rgba(0,0,0,0.5);
    }
    
    .center-btn.empty {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border: 3px dashed rgba(255,255,255,0.4);
    }
    
    .center-btn.ready {
        background: linear-gradient(135deg, #00b09b 0%, #96c93d 100%);
    }
    
    .center-btn.done {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    }
    
    .btn-icon {
        font-size: 4rem;
        margin-bottom: 8px;
        filter: drop-shadow(0 4px 8px rgba(0,0,0,0.3));
    }
    
    .btn-text {
        color: #fff;
        font-size: 1.4rem;
        font-weight: bold;
        text-shadow: 0 2px 4px rgba(0,0,0,0.3);
    }
    
    .btn-sub {
        color: rgba(255,255,255,0.85);
        font-size: 0.9rem;
        margin-top: 4px;
    }
    
    /* 状态信息 */
    .status-info {
        text-align: center;
        margin-top: 30px;
        padding: 20px;
    }
    
    .status-text {
        color: rgba(255,255,255,0.7);
        font-size: 1rem;
        line-height: 1.6;
    }
    
    .status-highlight {
        color: #96c93d;
        font-weight: bold;
    }
    
    .next-time {
        color: #ffd700;
        font-weight: bold;
        font-size: 1.1rem;
    }
    
    /* 批次列表 */
    .batch-list {
        width: 100%;
        max-width: 380px;
        margin-top: 25px;
    }
    
    .batch-item {
        background: rgba(255,255,255,0.06);
        border-radius: 16px;
        padding: 16px 20px;
        margin-bottom: 12px;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.08);
    }
    
    .batch-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 10px;
    }
    
    .batch-time {
        color: #ffd700;
        font-size: 1.1rem;
        font-weight: 600;
    }
    
    .batch-status {
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 500;
    }
    
    .batch-status.done {
        background: rgba(150, 201, 61, 0.2);
        color: #96c93d;
    }
    
    .batch-status.pending {
        background: rgba(255, 193, 7, 0.2);
        color: #ffc107;
    }
    
    .batch-meds {
        color: rgba(255,255,255,0.8);
        font-size: 0.9rem;
    }
    
    /* 药物卡片 */
    .med-card {
        background: rgba(255,255,255,0.06);
        border-radius: 16px;
        padding: 16px 20px;
        margin-bottom: 12px;
        border: 1px solid rgba(255,255,255,0.08);
    }
    
    .med-name {
        color: #fff;
        font-size: 1.05rem;
        font-weight: 600;
        margin-bottom: 4px;
    }
    
    .med-brand {
        color: rgba(255,255,255,0.5);
        font-size: 0.85rem;
    }
    
    .med-detail {
        color: rgba(255,255,255,0.6);
        font-size: 0.85rem;
        margin-top: 8px;
    }
    
    /* 底部导航 */
    .bottom-nav {
        position: fixed;
        bottom: 0;
        left: 50%;
        transform: translateX(-50%);
        width: 100%;
        max-width: 500px;
        background: rgba(15, 12, 41, 0.95);
        border-top: 1px solid rgba(255,255,255,0.1);
        display: flex;
        justify-content: space-around;
        padding: 12px 0 20px 0;
        backdrop-filter: blur(20px);
        z-index: 1000;
    }
    
    .nav-item {
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 8px 16px;
        cursor: pointer;
        border-radius: 12px;
        transition: all 0.2s;
        min-width: 60px;
    }
    
    .nav-item:hover {
        background: rgba(255,255,255,0.1);
    }
    
    .nav-item.active {
        background: rgba(102, 126, 234, 0.3);
    }
    
    .nav-item.disabled {
        opacity: 0.35;
        cursor: not-allowed;
    }
    
    .nav-icon {
        font-size: 1.4rem;
        margin-bottom: 4px;
    }
    
    .nav-text {
        font-size: 0.7rem;
        color: rgba(255,255,255,0.9);
        font-weight: 500;
    }
    
    /* 用户卡片 */
    .user-card {
        background: rgba(255,255,255,0.06);
        border-radius: 20px;
        padding: 30px;
        text-align: center;
        margin: 20px;
        border: 1px solid rgba(255,255,255,0.08);
    }
    
    .user-avatar {
        width: 90px;
        height: 90px;
        border-radius: 50%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        margin: 0 auto 16px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2.8rem;
        box-shadow: 0 8px 24px rgba(102, 126, 234, 0.4);
    }
    
    .user-name {
        color: #fff;
        font-size: 1.4rem;
        font-weight: bold;
        margin-bottom: 8px;
    }
    
    .user-stats {
        display: flex;
        justify-content: center;
        gap: 40px;
        margin-top: 24px;
    }
    
    .stat-item {
        text-align: center;
    }
    
    .stat-value {
        color: #fff;
        font-size: 1.4rem;
        font-weight: bold;
    }
    
    .stat-label {
        color: rgba(255,255,255,0.5);
        font-size: 0.8rem;
        margin-top: 4px;
    }
    
    /* 待开发页面 */
    .coming-soon {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        min-height: 60vh;
        padding: 40px;
    }
    
    .coming-soon-icon {
        font-size: 5rem;
        opacity: 0.25;
        margin-bottom: 20px;
    }
    
    .coming-soon-text {
        color: rgba(255,255,255,0.3);
        font-size: 1.3rem;
        font-weight: 500;
    }
    
    .coming-soon-sub {
        color: rgba(255,255,255,0.2);
        font-size: 0.9rem;
        margin-top: 10px;
    }
    
    /* 表单优化 */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div,
    .stTextArea > div > div > textarea {
        background: rgba(255,255,255,0.08) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        color: #fff !important;
        border-radius: 12px !important;
    }
    
    .stTextInput > div > div > input:focus,
    .stSelectbox > div > div:focus {
        border-color: #667eea !important;
        box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.3) !important;
    }
    
    /* 按钮样式 */
    .stButton > button {
        border-radius: 25px !important;
        padding: 12px 30px !important;
        font-weight: 600 !important;
        transition: all 0.2s !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3) !important;
    }
    
    /* 分割线 */
    hr {
        border-color: rgba(255,255,255,0.1) !important;
    }
</style>
""", unsafe_allow_html=True)

# ========================================
# 初始化
# ========================================

init_db()

if 'current_tab' not in st.session_state:
    st.session_state.current_tab = 0

if 'show_add_dialog' not in st.session_state:
    st.session_state.show_add_dialog = False

if 'show_list_dialog' not in st.session_state:
    st.session_state.show_list_dialog = False

if 'show_onboarding' not in st.session_state:
    user = get_user()
    st.session_state.show_onboarding = not user.is_onboarded if user else True

generate_daily_records()


# ========================================
# 用户引导页
# ========================================

def show_onboarding():
    """用户注册引导"""
    st.markdown("""
    <div style="text-align: center; padding: 50px 20px 30px;">
        <div style="font-size: 5rem; margin-bottom: 20px;">💊</div>
        <h1 style="color: #fff; font-size: 2rem; margin-bottom: 10px;">药不能停</h1>
        <p style="color: rgba(255,255,255,0.6); font-size: 1rem;">让我们先了解一下你</p>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("onboarding_form"):
        nickname = st.text_input("昵称", placeholder="请输入你的昵称")
        
        col1, col2 = st.columns(2)
        with col1:
            gender = st.selectbox("性别", ["male", "female", "other"],
                                  format_func=lambda x: {"male": "男", "female": "女", "other": "其他"}[x])
        with col2:
            birth_date = st.date_input("出生日期", value=date(1990, 1, 1))
        
        col3, col4 = st.columns(2)
        with col3:
            height = st.number_input("身高 (cm)", min_value=100.0, max_value=250.0, value=170.0, step=0.5)
        with col4:
            weight = st.number_input("体重 (kg)", min_value=30.0, max_value=200.0, value=60.0, step=0.5)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.form_submit_button("开始使用", type="primary", use_container_width=True):
            if nickname:
                complete_onboarding(nickname, gender, birth_date, height, weight)
                st.session_state.show_onboarding = False
                st.rerun()
            else:
                st.error("请输入昵称")


# ========================================
# 底部导航
# ========================================

def render_bottom_nav():
    """底部导航栏"""
    tabs = [
        {"icon": "💊", "text": "吃药!", "disabled": False},
        {"icon": "🍚", "text": "干饭!", "disabled": True},
        {"icon": "📈", "text": "趋势", "disabled": True},
        {"icon": "👤", "text": "我", "disabled": False}
    ]
    
    cols = st.columns(4)
    for i, tab in enumerate(tabs):
        with cols[i]:
            if tab["disabled"]:
                st.markdown(f"""
                <div style="text-align: center; opacity: 0.35; padding: 10px;">
                    <div style="font-size: 1.4rem;">{tab['icon']}</div>
                    <div style="font-size: 0.7rem; color: #888;">{tab['text']}</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                is_active = st.session_state.current_tab == i
                btn_type = "primary" if is_active else "secondary"
                if st.button(f"{tab['icon']}\n{tab['text']}", key=f"nav_{i}", 
                           type=btn_type, use_container_width=True):
                    st.session_state.current_tab = i
                    st.rerun()


# ========================================
# 添加服药计划对话框
# ========================================

def show_add_medication_dialog():
    """添加服药计划"""
    st.markdown("<h3 style='color: #fff; margin-bottom: 20px;'>添加服药计划</h3>", unsafe_allow_html=True)
    
    # 获取药物列表
    drug_list = get_all_drug_names()
    drug_options = ["请选择药物..."] + [d["display"] for d in drug_list] + ["自定义药物"]
    
    with st.form("add_med_form"):
        selected = st.selectbox("药物名称", drug_options)
        
        # 根据选择填充默认值
        selected_drug = None
        if selected not in ["请选择药物...", "自定义药物"]:
            for d in drug_list:
                if d["display"] == selected:
                    selected_drug = d["drug"]
                    break
        
        custom_name = ""
        custom_brand = ""
        if selected == "自定义药物":
            col_name, col_brand = st.columns(2)
            with col_name:
                custom_name = st.text_input("药物名称", placeholder="如: 维生素D3")
            with col_brand:
                custom_brand = st.text_input("品牌 (可选)", placeholder="如: 汤臣倍健")
        
        col1, col2 = st.columns(2)
        with col1:
            default_dosage = float(selected_drug.common_dosage) if selected_drug else 1.0
            dosage = st.number_input("剂量", min_value=0.0, value=default_dosage, step=0.5)
        with col2:
            units = ["mg", "g", "IU", "mcg", "片", "粒", "ml", "滴", "袋", "支", "吸"]
            default_unit_idx = 0
            if selected_drug and selected_drug.dosage_unit in units:
                default_unit_idx = units.index(selected_drug.dosage_unit)
            dosage_unit = st.selectbox("单位", units, index=default_unit_idx)
        
        # 服用时间
        st.markdown("**服用时间**")
        time_presets = {
            "早上 08:00": "08:00",
            "中午 12:00": "12:00",
            "晚上 18:00": "18:00",
            "睡前 22:00": "22:00",
            "自定义": "custom"
        }
        time_choice = st.radio("选择时间", list(time_presets.keys()), horizontal=True)
        
        if time_choice == "自定义":
            scheduled_time = st.text_input("输入时间", value=get_recent_scheduled_time(),
                                          placeholder="如: 08:00 或 08:00,20:00")
        else:
            scheduled_time = time_presets[time_choice]
        
        alarm_enabled = st.checkbox("开启闹钟提醒", value=False)
        notes = st.text_area("备注 (可选)", placeholder="如: 饭后服用", height=80)
        
        col_cancel, col_submit = st.columns(2)
        with col_cancel:
            if st.form_submit_button("取消", use_container_width=True):
                st.session_state.show_add_dialog = False
                st.rerun()
        with col_submit:
            if st.form_submit_button("添加", type="primary", use_container_width=True):
                # 确定药物名称
                if selected == "自定义药物":
                    final_name = custom_name
                    final_brand = custom_brand
                    final_category = "medicine"
                elif selected_drug:
                    final_name = selected_drug.name
                    final_brand = selected_drug.brand_name
                    final_category = selected_drug.category
                    increment_drug_usage(selected_drug.id)
                else:
                    final_name = ""
                    final_brand = ""
                    final_category = "medicine"
                
                if final_name:
                    add_medication(
                        name=final_name,
                        brand_name=final_brand,
                        category=final_category,
                        dosage=dosage,
                        dosage_unit=dosage_unit,
                        scheduled_times=scheduled_time,
                        alarm_enabled=alarm_enabled,
                        notes=notes
                    )
                    generate_daily_records()
                    st.session_state.show_add_dialog = False
                    st.success(f"已添加: {final_name}")
                    st.rerun()
                else:
                    st.error("请选择或输入药物名称")


# ========================================
# 查看服药计划对话框
# ========================================

def show_medication_list_dialog():
    """查看和管理服药计划"""
    st.markdown("<h3 style='color: #fff; margin-bottom: 20px;'>服药计划</h3>", unsafe_allow_html=True)
    
    # 按时间分组显示
    grouped = get_medications_grouped_by_time()
    
    if not grouped:
        st.info("暂无服药计划")
        if st.button("返回", use_container_width=True):
            st.session_state.show_list_dialog = False
            st.rerun()
        return
    
    for time_str, meds in grouped.items():
        st.markdown(f"""
        <div style="background: rgba(255,215,0,0.1); padding: 8px 16px; border-radius: 10px; 
                    margin: 15px 0 10px 0; display: inline-block;">
            <span style="color: #ffd700; font-weight: 600;">⏰ {time_str}</span>
        </div>
        """, unsafe_allow_html=True)
        
        for med in meds:
            col1, col2 = st.columns([4, 1])
            with col1:
                brand_text = f" ({med.brand_name})" if med.brand_name else ""
                st.markdown(f"""
                <div style="padding: 10px 0;">
                    <div style="color: #fff; font-weight: 500;">{med.name}{brand_text}</div>
                    <div style="color: rgba(255,255,255,0.5); font-size: 0.85rem;">
                        {med.dosage}{med.dosage_unit}
                        {' · 🔔 已开启提醒' if med.alarm_enabled else ''}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            with col2:
                if st.button("✕", key=f"del_{med.id}", help="删除"):
                    delete_medication(med.id)
                    st.rerun()
    
    st.markdown("<hr>", unsafe_allow_html=True)
    if st.button("返回", use_container_width=True):
        st.session_state.show_list_dialog = False
        st.rerun()


# ========================================
# 吃药页面
# ========================================

def page_medication():
    """吃药!主页面"""
    
    # 顶部栏: 左边加号，中间标题，右边查看
    col1, col2, col3 = st.columns([1, 3, 1])
    with col1:
        if st.button("➕", key="add_btn", help="添加服药计划"):
            st.session_state.show_add_dialog = True
            st.rerun()
    with col2:
        st.markdown("<h3 style='color: #fff; text-align: center; margin: 0;'>药不能停</h3>", 
                    unsafe_allow_html=True)
    with col3:
        if st.button("📋", key="list_btn", help="查看服药计划"):
            st.session_state.show_list_dialog = True
            st.rerun()
    
    st.markdown("<hr style='margin: 10px 0 30px 0;'>", unsafe_allow_html=True)
    
    # 获取状态
    medications = get_all_medications()
    total, taken, pending = get_today_status()
    batches = get_today_batches()
    next_time, next_records = get_next_batch()
    
    # 主按钮区域
    st.markdown("<div style='height: 20px'></div>", unsafe_allow_html=True)
    
    if len(medications) == 0:
        # 无服药计划
        st.markdown("""
        <div style="text-align: center; padding: 30px;">
            <div style="width: 200px; height: 200px; border-radius: 50%;
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        border: 3px dashed rgba(255,255,255,0.4);
                        margin: 0 auto; display: flex; flex-direction: column;
                        align-items: center; justify-content: center;
                        box-shadow: 0 20px 60px rgba(0,0,0,0.4);">
                <div style="font-size: 4rem;">➕</div>
                <div style="color: #fff; font-size: 1.1rem; margin-top: 8px;">添加服药计划</div>
            </div>
            <p style="color: rgba(255,255,255,0.5); margin-top: 30px; font-size: 0.95rem;">
                点击左上角 ➕ 添加你的第一个服药计划
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    elif pending > 0:
        # 有待服用的药
        st.markdown(f"""
        <div style="text-align: center; padding: 20px;">
            <div style="width: 200px; height: 200px; border-radius: 50%;
                        background: linear-gradient(135deg, #00b09b 0%, #96c93d 100%);
                        margin: 0 auto; display: flex; flex-direction: column;
                        align-items: center; justify-content: center;
                        box-shadow: 0 20px 60px rgba(0, 176, 155, 0.4);
                        position: relative; overflow: hidden;">
                <div style="font-size: 4rem; filter: drop-shadow(0 4px 8px rgba(0,0,0,0.3));">💊</div>
                <div style="color: #fff; font-size: 1.5rem; font-weight: bold; 
                            text-shadow: 0 2px 4px rgba(0,0,0,0.3);">吃药!</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # 显示下一批次信息
        if next_time:
            # next_records 现在是字典列表
            next_med_names = ", ".join([r["medication_name"] for r in next_records]) if next_records else ""
            st.markdown(f"""
            <div style="text-align: center; margin-top: 25px;">
                <div style="color: rgba(255,255,255,0.7); font-size: 0.95rem;">
                    当前批次 <span style="color: #ffd700; font-weight: bold;">{next_time}</span>
                </div>
                <div style="color: rgba(255,255,255,0.5); font-size: 0.85rem; margin-top: 5px;">
                    还有 <span style="color: #96c93d; font-weight: bold;">{pending}</span> 种药物待服用
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        # 服药按钮
        if st.button("✅ 吃药!", type="primary", use_container_width=True, key="take_btn"):
            if next_time:
                mark_batch_taken(next_time)
                # 检查是否还有下一批次
                new_next_time, new_next_records = get_next_batch()
                if new_next_time:
                    st.success(f"已完成 {next_time} 的服药! 下次服药: {new_next_time}")
                else:
                    st.success("🎉 今日服药已全部完成!")
                st.rerun()
        
    else:
        # 今日已完成
        st.markdown(f"""
        <div style="text-align: center; padding: 20px;">
            <div style="width: 200px; height: 200px; border-radius: 50%;
                        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
                        margin: 0 auto; display: flex; flex-direction: column;
                        align-items: center; justify-content: center;
                        box-shadow: 0 20px 60px rgba(79, 172, 254, 0.4);">
                <div style="font-size: 4rem;">🎉</div>
                <div style="color: #fff; font-size: 1.2rem; font-weight: bold;">今日已完成</div>
            </div>
            <p style="color: rgba(255,255,255,0.6); margin-top: 25px; font-size: 0.95rem;">
                太棒了! 已服用全部 <span style="color: #4facfe; font-weight: bold;">{total}</span> 种药物
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # 显示今日批次列表
    if len(batches) > 0:
        st.markdown("<div style='height: 30px'></div>", unsafe_allow_html=True)
        st.markdown("<h4 style='color: rgba(255,255,255,0.8);'>今日批次</h4>", unsafe_allow_html=True)
        
        for time_str, records, all_taken in batches:
            status_text = "已完成" if all_taken else "待服用"
            
            # records 现在是字典列表
            med_names = [f"{r['medication_name']} {r['dosage']}{r['dosage_unit']}" for r in records]
            
            st.markdown(f"""
            <div style="background: rgba(255,255,255,0.06); border-radius: 14px; 
                        padding: 14px 18px; margin-bottom: 10px;
                        border: 1px solid rgba(255,255,255,0.08);">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <span style="color: #ffd700; font-weight: 600;">⏰ {time_str}</span>
                    <span style="background: {'rgba(150,201,61,0.2)' if all_taken else 'rgba(255,193,7,0.2)'};
                                 color: {'#96c93d' if all_taken else '#ffc107'};
                                 padding: 3px 10px; border-radius: 12px; font-size: 0.75rem;">
                        {status_text}
                    </span>
                </div>
                <div style="color: rgba(255,255,255,0.7); font-size: 0.85rem; margin-top: 8px;">
                    {' · '.join(med_names)}
                </div>
            </div>
            """, unsafe_allow_html=True)


# ========================================
# 干饭页面 (待开发)
# ========================================

def page_food():
    """干饭页面"""
    st.markdown("""
    <div style="text-align: center; padding: 100px 20px;">
        <div style="font-size: 5rem; opacity: 0.25;">🍚</div>
        <h2 style="color: rgba(255,255,255,0.3); margin-top: 20px;">干饭!</h2>
        <p style="color: rgba(255,255,255,0.2); margin-top: 10px;">敬请期待</p>
        <p style="color: rgba(255,255,255,0.15); font-size: 0.85rem; margin-top: 20px;">
            拍照记录每日饮食摄入
        </p>
    </div>
    """, unsafe_allow_html=True)


# ========================================
# 趋势页面 (待开发)
# ========================================

def page_trend():
    """趋势页面"""
    st.markdown("""
    <div style="text-align: center; padding: 100px 20px;">
        <div style="font-size: 5rem; opacity: 0.25;">📈</div>
        <h2 style="color: rgba(255,255,255,0.3); margin-top: 20px;">趋势</h2>
        <p style="color: rgba(255,255,255,0.2); margin-top: 10px;">敬请期待</p>
        <p style="color: rgba(255,255,255,0.15); font-size: 0.85rem; margin-top: 20px;">
            健康数据趋势分析
        </p>
    </div>
    """, unsafe_allow_html=True)


# ========================================
# 我的页面
# ========================================

def page_profile():
    """我的页面"""
    user = get_user()
    if not user:
        st.error("用户信息不存在")
        return
    
    gender_emoji = {"male": "👨", "female": "👩", "other": "🧑"}.get(user.gender, "🧑")
    age = date.today().year - user.birth_date.year if user.birth_date else ""
    
    st.markdown(f"""
    <div style="text-align: center; padding: 30px 20px;">
        <div style="width: 90px; height: 90px; border-radius: 50%;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    margin: 0 auto; display: flex; align-items: center; justify-content: center;
                    font-size: 2.8rem; box-shadow: 0 8px 24px rgba(102, 126, 234, 0.4);">
            {gender_emoji}
        </div>
        <h2 style="color: #fff; margin-top: 16px; margin-bottom: 5px;">{user.nickname or '未设置昵称'}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # 健康信息
    st.markdown(f"""
    <div style="background: rgba(255,255,255,0.06); border-radius: 16px; padding: 20px; margin: 15px 0;">
        <h4 style="color: rgba(255,255,255,0.7); margin-bottom: 16px; font-size: 0.9rem;">健康信息</h4>
        <div style="display: flex; justify-content: space-around; text-align: center;">
            <div>
                <div style="color: #fff; font-size: 1.3rem; font-weight: bold;">{user.height:.0f}</div>
                <div style="color: rgba(255,255,255,0.5); font-size: 0.75rem;">身高(cm)</div>
            </div>
            <div>
                <div style="color: #fff; font-size: 1.3rem; font-weight: bold;">{user.weight:.0f}</div>
                <div style="color: rgba(255,255,255,0.5); font-size: 0.75rem;">体重(kg)</div>
            </div>
            <div>
                <div style="color: #fff; font-size: 1.3rem; font-weight: bold;">{age or '-'}</div>
                <div style="color: rgba(255,255,255,0.5); font-size: 0.75rem;">年龄</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # 服药统计
    stats = get_statistics(30)
    st.markdown(f"""
    <div style="background: rgba(255,255,255,0.06); border-radius: 16px; padding: 20px; margin: 15px 0;">
        <h4 style="color: rgba(255,255,255,0.7); margin-bottom: 16px; font-size: 0.9rem;">近30天服药统计</h4>
        <div style="display: flex; justify-content: space-around; text-align: center;">
            <div>
                <div style="color: #96c93d; font-size: 1.3rem; font-weight: bold;">{stats['compliance_rate']}%</div>
                <div style="color: rgba(255,255,255,0.5); font-size: 0.75rem;">服药率</div>
            </div>
            <div>
                <div style="color: #4facfe; font-size: 1.3rem; font-weight: bold;">{stats['taken_records']}</div>
                <div style="color: rgba(255,255,255,0.5); font-size: 0.75rem;">已服用</div>
            </div>
            <div>
                <div style="color: #ffc107; font-size: 1.3rem; font-weight: bold;">{stats['missed_records']}</div>
                <div style="color: rgba(255,255,255,0.5); font-size: 0.75rem;">漏服</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # 编辑信息
    with st.expander("编辑个人信息"):
        with st.form("edit_profile"):
            new_nickname = st.text_input("昵称", value=user.nickname or "")
            col1, col2 = st.columns(2)
            with col1:
                new_height = st.number_input("身高 (cm)", value=float(user.height or 170), step=0.5)
            with col2:
                new_weight = st.number_input("体重 (kg)", value=float(user.weight or 60), step=0.5)
            
            if st.form_submit_button("保存", use_container_width=True):
                update_user(nickname=new_nickname, height=new_height, weight=new_weight)
                st.success("已保存")
                st.rerun()


# ========================================
# 主程序
# ========================================

def main():
    if st.session_state.show_onboarding:
        show_onboarding()
        return
    
    # 显示对话框
    if st.session_state.show_add_dialog:
        show_add_medication_dialog()
        return
    
    if st.session_state.show_list_dialog:
        show_medication_list_dialog()
        return
    
    # 主页面
    if st.session_state.current_tab == 0:
        page_medication()
    elif st.session_state.current_tab == 1:
        page_food()
    elif st.session_state.current_tab == 2:
        page_trend()
    elif st.session_state.current_tab == 3:
        page_profile()
    
    # 底部导航
    st.markdown("<div style='height: 100px'></div>", unsafe_allow_html=True)
    render_bottom_nav()


if __name__ == "__main__":
    main()
