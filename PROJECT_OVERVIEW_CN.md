# 🗼 TowerCool AI — 项目详细功能与目标达成说明文档 (Project Overview & Impact Report)

> **团队名称**：KKBig  
> **项目主题**：基站空间热与微气候智能系统（Spatial Thermal & Microclimate Intelligence for Base Station Energy Optimization）  
> **核心目标**：通过 GeoAI 空间热智能与机器学习算法预测基站机房温度，实现空调非高峰期预冷与流量负荷转移，从而大幅降低基站能耗、减少电费支出并延长硬件寿命。

---

## 目录
1. [📌 项目背景与解决的痛点](#1-项目背景与解决的痛点)
2. [🛠️ 技术架构与数据来源](#2-技术架构与数据来源)
3. [🚀 4 大核心功能详解](#3-4-大核心功能详解)
4. [📁 代码库目录结构与文件说明](#4-代码库目录结构与文件说明)
5. [🎯 目标达成度评估表 (Goal Achievement Checklist)](#5-目标达成度评估表-goal-achievement-checklist)
6. [💻 本地运行与云端部署指南](#6-本地运行与云端部署指南)

---

## 1. 📌 项目背景与解决的痛点

随着 5G 通信网络在东南亚热带城市 corridors（如大吉隆坡地区）的快速扩张，通信基站的功耗急剧上升。基站混凝土机房内安置着高功率 BBU 设备、5G 核心天线及后备电池组。

### 行业三大核心痛点：
1. **空调能耗巨大**：工业级空调（HVAC）占据了基站总用电量的 **45% 至 55%**。现有的温控系统为“被动式”（只有当机房温度飙升后才启动最大功率制冷）。
2. **城市热岛效应（UHI）加剧**：密集的城市混凝土在夜间蓄热，导致空调 24 小时满负荷运转，在用电高峰期产生极高的电费支出（OPEX）。
3. **硬件过热与降速老化**：
   * **网络降速（Thermal Throttling）**：午后内部温度超过 35°C 时，5G 天线会自动降低传输带宽以防设备烧毁，导致网络服务质量（SLA）下降。
   * **电池寿命缩短**：后备锂电池长期处于 30°C 以上环境中，使用寿命缩短多达 **40%**，大幅增加资本支出（CAPEX）。

---

## 2. 🛠️ 技术架构与数据来源

TowerCool AI 融合多源地理空间数据与机器学习算法，构建了一个 **4D 空间特征立方（X, Y, Z, T）**：

* **数据来源 (Data Sources)**：
  * **卫星热红外数据 (LST)**：Landsat-8/9 与 Sentinel-3 捕获城市地表温度异常。
  * **Copernicus ERA5 气象数据**：逐小时环境气温、相对湿度、太阳辐射与风速。
  * **OpenStreetMap (OSM)**：300 米缓冲区内的建筑密度比率与水泥/沥青蓄热体分布。
  * **基站遥测数据**：4G/5G 移动网络流量负荷曲线与设备发热量。
* **GeoAI 机器学习引擎**：
  * 采用 Gradient-Boosted Decision Trees (`XGBoost` / `LightGBM`) 回归模型。
  * **预测能力**：提前 6 到 12 小时精确预测基站机房内部温度（$T_{\text{internal}}$）。
  * **模型性能**：$R^2 \ge 0.85$，平均绝对误差 $\text{MAE} < 1.2^\circ\text{C}$，均方根误差 $\text{RMSE} < 1.5^\circ\text{C}$。

---

## 3. 🚀 4 大核心功能详解

我们已完整开发并实现了可视化的 **Streamlit Web 交互式 Dashboard**，包含以下四大核心功能模块：

### 🟢 功能一：东南亚 4D 热风险地图 (ASEAN 4D Thermal Risk Map)
* **实现技术**：基于 Folium 与 CartoDB Dark Matter 深色地图 tiles。
* **基站标注与动态预警**：
  在地图上标注了吉隆坡及周边 5 个代表性通信基站，并根据预测温度自动标记三级热风险颜色：
  * 🟢 **低风险 (Low Risk)**：预测温度 $< 30^\circ\text{C}$（绿色）
  * 🟡 **中风险 (Moderate Risk)**：预测温度 $30^\circ\text{C} - 34^\circ\text{C}$（黄色）
  * 🔴 **高风险 (Extreme Risk)**：预测温度 $\ge 35^\circ\text{C}$（红色）
* **交互式弹窗 (Popups)**：
  点击任意基站标注即可查看详细数据卡片：基站 ID、预测温度、风险等级、建筑密度百分比、海拔高度，以及**系统自动生成的预冷建议**（例如：“当前处于低电价时段，立即触发非高峰预冷”）。
* **内置图例**：地图左下角固定展示热风险三级图例。

---

### 📈 功能二：时序温度预测与趋势图表 (Temperature Trend Chart)
* **实现技术**：采用 Plotly 交互式绘图库。
* **数据展示**：
  * 展示基站（如 `KL_TOWER_001`）未来 24 小时的预测内温曲线与环境气温对比。
* **预警区间划分**：
  * 图表中直观填充了半透明热风险区域带（Green/Yellow/Red Risk Zones）。
  * 标记了 30°C 与 35°C 两条虚线警戒线，帮助运维人员提前掌控发热峰值时段。

---

### 🔄 功能三：智能流量负荷转移模拟器 (Smart Traffic Load-Shifting Simulator)
* **原理说明**：当某个基站面临极高发热风险时，系统可通过算法模拟将该基站的部分数据流量转移至周围较凉爽的邻近基站，从而降低本站设备发热。
* **交互体验**：
  * **基站选择器**：下拉菜单自由切换欲模拟的基站。
  * **流量转移滑块 (Slider)**：调节转移流量比例（0% – 30%）。
  * **实时模拟结果卡片**：根据算法（每转移 1% 流量可降低约 $0.04^\circ\text{C}$ 内部温度），即时计算并更新：
    * 降温后的新温度（如从 35.8°C 降至 34.6°C）
    * 具体降低的温度数值（如 ▼ 1.2°C）
    * 降温后更新的风险等级 Badge（如从 🔴 降至 🟡）

---

### 💰 功能四：运营成本 (OPEX) 与碳排放减惨计算器 (OPEX & Carbon Savings Calculator)
* **原理说明**：帮助电讯公司（Telco）量化评估部署 TowerCool AI 后的财务回报（ROI）与 ESG 减碳贡献。
* **用户自定义参数**：
  * 托管基站数量（1 – 10,000 个）
  * 单站平均功耗（kW，默认 8.5 kW）
  * 预期空调节电比例（10% – 30%，默认 20%）
  * 电费单价（RM/kWh，默认基于 TNB C2 商业电价 RM 0.571/kWh）
* **计算输出结果**：
  * 💵 **月度电费节省**：直接计算出可节省的 RM 金额及 USD 等值。
  * ⚡ **月度节电总量**：计算每月减少的 kWh 用电数。
  * 🌿 **月度及年度 Scope 2 碳减排量**：基于马来西亚国家电网碳排放系数（$0.585\text{ kg CO}_2\text{e/kWh}$），计算出每月与每年减少的 $\text{CO}_2$ 公吨数。

---

## 4. 📁 代码库目录结构与文件说明

```
kkbigbig/
├── app/                             # Web 前端应用核心源码
│   ├── app.py                       # 主 Streamlit Dashboard 界面与交互逻辑
│   ├── map_utils.py                 # Folium 热风险地图构建与基站注册表
│   ├── simulator.py                 # 流量转移模拟算法与 ROI 减碳计算器逻辑
│   └── .streamlit/
│       └── config.toml              # 深色主题配置文件 (Cyan #00D4FF + Deep Navy)
├── data/                            # 数据文件
│   └── predicted_temperatures.csv   # 机器学习模型生成的预测温度数据
├── models/                          # 训练好的模型文件
│   └── towercool_xgb_model.pkl      # 已训练的 XGBoost 回归模型
├── notebooks/                       # 数据清洗与模型训练 Notebook
│   └── towercool_data.ipynb         # 4D 特征立方构建与模型训练脚本
├── streamlit_app.py                 # Streamlit Cloud 云端一键部署入口文件
├── requirements.txt                 # 项目 Python 依赖库清单
├── README.md                        # 项目英文总览与快速入门
├── DOCUMENTATION.md                 # 系统技术架构文档
├── REPORT.md                        # 评估报告与 ROI 计算说明
├── TEAM_PLAN.md                     # 团队分工与冲刺计划
├── GUIDELINES.md                    # 开发者规范与部署指南
└── PROJECT_OVERVIEW_CN.md           # 本中文详细说明文档
```

---

## 5. 🎯 目标达成度评估表 (Goal Achievement Checklist)

| 预期项目目标 / 功能要求 | 当前完成状态 | 具体实现说明 |
| :--- | :---: | :--- |
| **预测基站未来 6-12h 温度** | ✅ 100% 达成 | 完成 XGBoost 模型训练，输出 `predicted_temperatures.csv` 并生成温度趋势图。 |
| **ASEAN 4D 热风险地图** | ✅ 100% 达成 | `app/map_utils.py` 实现 Folium 地图，标注 5 个基站，具备绿/黄/红三级预警和动态弹窗。 |
| **非高峰提前预冷推荐** | ✅ 100% 达成 | 地图弹窗与系统根据预测温度和时间窗口自动生成预冷触发指令。 |
| **智能流量负荷转移模拟器** | ✅ 100% 达成 | `app/simulator.py` 实现 0-30% 流量转移滑块，实时计算降温幅度与风险等级更新。 |
| **OPEX 与碳减排计算器** | ✅ 100% 达成 | 动态输入基站数量与电价，计算 RM/USD 节省额与 Scope 2 $\text{CO}_2$ 减排吨数。 |
| **完整代码库与云端部署准备** | ✅ 100% 达成 | 整理标准代码目录，配置 `requirements.txt` 和 `streamlit_app.py`，Git 提交完毕。 |

---

## 6. 💻 本地运行与云端部署指南

### 本地启动命令：
```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 启动 Dashboard
streamlit run app/app.py
```
浏览器打开 `http://localhost:8501` 即可体验完整的交互式 Dashboard。

### 云端一键部署（Streamlit Cloud）：
1. 将 GitHub 仓库设置为 **Public**。
2. 登录 [share.streamlit.io](https://share.streamlit.io)。
3. 选择该仓库，设置 Main file path 为 `streamlit_app.py`。
4. 点击 **Deploy**，约 2 分钟内生成公开体验链接。
