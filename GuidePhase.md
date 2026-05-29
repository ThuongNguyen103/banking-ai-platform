# Intelligent Digital Banking Analytics Platform

# Tổng quan dự án

## Tên đề tài

**Intelligent Digital Banking Analytics Platform**

---

# Mục tiêu thực sự của hệ thống

Biến dữ liệu ngân hàng thô thành:

* AI Fraud Detection
* Customer Intelligence
* Behavioral Analytics
* Risk Scoring
* Explainable Banking AI
* Realtime Decision Dashboard

Nói đơn giản:

Hệ thống này đóng vai trò như một:

# “Bộ não AI cho ngân hàng số”

---

# TOÀN BỘ KIẾN TRÚC HỆ THỐNG

```text
Raw Banking Data
        ↓
Data Cleaning & Processing
        ↓
Feature Engineering Pipeline
        ↓
Customer-Level Feature Store
        ↓
Machine Learning Layer
        ↓
Explainable AI Layer
        ↓
Realtime Banking Dashboard
```

---

# DỮ LIỆU ĐẦU VÀO

Hệ thống sử dụng 6 bảng dữ liệu lớn:

| Dataset     | Ý nghĩa                |
| ----------- | ---------------------- |
| customer    | thông tin khách hàng   |
| transaction | lịch sử giao dịch      |
| activity    | hành vi mobile banking |
| deposit     | tiền gửi               |
| lending     | khoản vay              |
| card        | thẻ tín dụng / debit   |

---

# PHASE 1 — DATA FOUNDATION

## Mục tiêu

Biến raw banking data thành dữ liệu sạch có thể dùng cho AI.

---

# 1. LOAD DATA

Hệ thống đọc toàn bộ file CSV và convert thành Pandas DataFrame.

Ví dụ:

```python
datasets = load_datasets()
```

Quá trình:

```text
CSV File
↓
Pandas DataFrame
↓
Structured Banking Data
```

---

# 2. DATA CLEANING

Đây là bước cực kỳ quan trọng trong Data Engineering.

Hệ thống xử lý:

| Problem             | Ý nghĩa          |
| ------------------- | ---------------- |
| Missing values      | dữ liệu thiếu    |
| Duplicated rows     | dữ liệu trùng    |
| Wrong data types    | sai kiểu dữ liệu |
| Invalid dates       | ngày lỗi         |
| Categorical cleanup | chuẩn hóa text   |

---

## Ví dụ thực tế

### CLIENT_CREATE_DATE

Ban đầu:

```text
"2019-01-03"
```

là kiểu string.

Sau khi clean:

```python
datetime
```

để AI có thể tính:

```python
customer_tenure_days
```

---

# 3. FEATURE ENGINEERING

Đây là phần quan trọng nhất của toàn hệ thống AI.

---

# FEATURE LÀ GÌ?

Feature = tín hiệu AI.

Ví dụ:

| Raw Data          | Feature                |
| ----------------- | ---------------------- |
| 1 triệu giao dịch | avg_transaction_amount |
| app activity      | night_activity_ratio   |
| device data       | unique_devices         |
| lending data      | loan_to_balance_ratio  |

---

# TẠI SAO FEATURE QUAN TRỌNG?

AI không hiểu:

* CSV
* transaction logs
* raw tables

AI chỉ hiểu:

# Numeric Signals

Bạn đã biến dữ liệu ngân hàng thành:

* behavioral signals
* financial signals
* fraud signals
* engagement signals

Đây chính là:

# Banking Intelligence Layer

---

# PHASE 2 — ADVANCED FEATURE PIPELINE

Đây là phần giúp project khác biệt hoàn toàn với project sinh viên thông thường.

---

# 1. TRANSACTION FEATURES

Bạn build:

| Feature                   | Ý nghĩa                  |
| ------------------------- | ------------------------ |
| avg_transaction_amount    | mức giao dịch trung bình |
| max_transaction_amount    | giao dịch lớn nhất       |
| total_transaction_count   | tần suất giao dịch       |
| weekend_transaction_ratio | hành vi cuối tuần        |
| night_transaction_ratio   | hành vi ban đêm          |

---

# TẠI SAO QUAN TRỌNG?

Fraud thường có pattern:

| Fraud Signal        | Ý nghĩa      |
| ------------------- | ------------ |
| giao dịch đêm       | abnormal     |
| amount lớn đột biến | suspicious   |
| giao dịch liên tục  | bot behavior |

---

# 2. DEVICE INTELLIGENCE

Bạn build:

| Feature           | Ý nghĩa              |
| ----------------- | -------------------- |
| unique_devices    | số thiết bị          |
| unique_os         | số hệ điều hành      |
| proxy_usage_ratio | tỷ lệ dùng proxy/VPN |
| device_risk_score | điểm rủi ro thiết bị |

---

# Ý NGHĨA THỰC TẾ

Ngân hàng cực kỳ quan tâm:

# Account Takeover Attack

Ví dụ:

* user thường dùng iPhone
* hôm nay login Android lạ
* IP proxy
* thiết bị mới

=> fraud risk tăng mạnh

---

# 3. NETWORK FEATURES

Bạn build:

| Feature                    | Ý nghĩa               |
| -------------------------- | --------------------- |
| unique_beneficiaries       | số người nhận tiền    |
| merchant_diversity         | đa dạng merchant      |
| high_beneficiary_diversity | chuyển tiền nhiều nơi |

---

# Ý NGHĨA THỰC TẾ

Fraud rings thường:

* chuyển tiền qua nhiều account
* money laundering
* mule account network

Đây là:

# Graph-based Financial Intelligence

---

# 4. FINANCIAL FEATURES

Bạn build:

| Feature                  | Ý nghĩa           |
| ------------------------ | ----------------- |
| AVG_CA_BALANCE           | số dư             |
| AVG_LOAN_AMOUNT          | khoản vay         |
| credit_utilization_ratio | mức dùng hạn mức  |
| loan_to_balance_ratio    | tỷ lệ vay/tài sản |

---

# Ý NGHĨA

Đây là:

* credit health
* financial stability
* debt stress

Ngân hàng sử dụng rất nhiều.

---

# 5. RISK ENGINE

Bạn build:

| Feature                | Ý nghĩa            |
| ---------------------- | ------------------ |
| risk_score             | điểm rủi ro        |
| engagement_score       | độ active          |
| financial_health_score | sức khỏe tài chính |

---

# KẾT QUẢ PHASE 2

Bạn đã build:

# Customer-Level Feature Store

---

# FEATURE STORE LÀ GÌ?

Một bảng AI-ready:

```text
CUSTOMER_NUMBER | feature1 | feature2 | feature3
```

Toàn bộ hệ thống AI:

* fraud
* recommendation
* segmentation

đều sử dụng bảng này.

Đây là kiến trúc enterprise thật sự.

---

# PHASE 3 — MACHINE LEARNING LAYER

Đây là nơi AI bắt đầu hoạt động.

---

# 1. FRAUD MODEL

Bạn build:

# Fraud Detection AI

---

# VẤN ĐỀ THỰC TẾ

Dataset không có:

```text
fraud = 1 / 0
```

nên bạn sử dụng:

* anomaly detection
* risk heuristics
* behavioral anomaly

---

# AI HỌC GÌ?

AI học rằng:

### Normal User

* 2 devices
* transaction nhỏ
* daytime usage

### Suspicious User

* 20 devices
* giao dịch đêm
* proxy
* transfer nhiều nơi

=> anomaly score tăng mạnh

---

# 2. PERSONA CLUSTERING

Bạn build:

# Customer Segmentation AI

---

# CLUSTERING LÀ GÌ?

AI tự chia nhóm khách hàng mà không cần labels.

Ví dụ:

| Cluster | Kiểu người dùng |
| ------- | --------------- |
| 0       | high net worth  |
| 1       | inactive users  |
| 2       | digital active  |
| 3       | risky customers |

---

# Ý NGHĨA THỰC TẾ

Đây là:

# Customer 360 Intelligence

rất quan trọng trong:

* marketing
* personalization
* product targeting

---

# 3. RECOMMENDATION ENGINE

Bạn build:

# AI Product Recommendation

Ví dụ:

| Signal          | Recommendation |
| --------------- | -------------- |
| balance cao     | investment     |
| active spending | credit card    |
| low engagement  | savings        |
| salary flow     | personal loan  |

---

# Ý NGHĨA

Đây là:

* next best action
* cross-selling
* AI personalization

---

# PHASE 4 — EXPLAINABLE AI (XAI)

Đây là phần cực kỳ mạnh trong hackathon.

---

# PROBLEM CỦA AI

AI thường là:

# Black Box

Ngân hàng KHÔNG chấp nhận:

* AI nói fraud
* nhưng không biết tại sao

---

# 1. FEATURE IMPORTANCE

Bạn đo:

feature nào ảnh hưởng mạnh nhất tới risk.

Ví dụ:

| Feature                  | Importance |
| ------------------------ | ---------- |
| total_transaction_amount | cao        |
| device_risk_score        | cao        |
| night_transaction_ratio  | cao        |

---

# Ý NGHĨA

AI giải thích rằng:

Risk tăng chủ yếu do:

* giao dịch lớn
* hành vi đêm
* thiết bị bất thường

---

# 2. SHAP EXPLANATION

Đây là công nghệ Explainable AI rất nổi tiếng.

---

# SHAP GIẢI THÍCH GÌ?

Mỗi feature đóng góp bao nhiêu vào prediction.

Ví dụ:

| Feature           | Contribution |
| ----------------- | ------------ |
| proxy usage       | +40% risk    |
| night transaction | +25%         |
| new device        | +20%         |

---

# ĐÂY LÀ ENTERPRISE AI THẬT SỰ

Vì phục vụ:

* compliance
* auditability
* AI governance

---

# 3. RULE EXPLANATION

Bạn còn build:

# Human-readable explanations

Ví dụ:

```text
Highly volatile transaction behavior
```

---

# Ý NGHĨA

Business users:

* fraud analyst
* manager
* auditor

đều đọc hiểu ngay.

---

# PHASE 5 — DASHBOARD PLATFORM

Đây là Presentation Layer.

---

# Bạn build:

# Interactive Banking Intelligence Dashboard

---

# Dashboard gồm

| Capability         | Ý nghĩa           |
| ------------------ | ----------------- |
| realtime filtering | lọc realtime      |
| anomaly inspection | xem fraud         |
| customer drilldown | xem từng customer |
| explainable AI     | giải thích AI     |
| risk analytics     | phân tích risk    |

---

# 1. REALTIME INTERACTION

User có thể:

* chọn customer
* filter risk
* filter transactions
* inspect anomaly

---

# 2. ANOMALY INSPECTION

Fraud analysts có thể xem:

| Customer | Risk       |
| -------- | ---------- |
| user A   | suspicious |
| user B   | normal     |

---

# 3. FILTERING

Ví dụ:

* high risk only
* high loan only
* active digital users
* risky device users

---

# TỔNG KIẾN TRÚC CỦA BẠN

## Data Layer

```text
CSV → cleaned tables
```

---

## Feature Engineering Layer

```text
raw banking logs
↓
AI features
```

---

## ML Layer

* Fraud AI
* Segmentation AI
* Recommendation AI

---

## Explainability Layer

* SHAP
* Feature Importance
* Rule Explanations

---

## Presentation Layer

* Interactive Dashboard
* Risk Analytics
* AI Monitoring

---

# ĐIỀU QUAN TRỌNG NHẤT

Project của bạn KHÔNG còn là:

```text
train model rồi show accuracy
```

nữa.

---

# MÀ LÀ

# End-to-End AI Banking Intelligence Platform

Đây chính là mindset cực kỳ quan trọng khi pitch hackathon.
