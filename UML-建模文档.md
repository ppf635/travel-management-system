# 旅游业务管理系统 — UML 建模文档

## 1. 用例建模

### 1.1 系统用例图

```mermaid
graph TB
    subgraph 旅游业务管理系统
        %% 游客用例
        UC1[浏览旅游团]
        UC2[查看旅游团详情]
        UC3[在线提交申请]
        UC4[查询我的申请]
        UC5[录入参加者信息]

        %% 前台接待用例
        UC6[新建申请]
        UC7[查询/筛选申请]
        UC8[查看申请详情]
        UC9[支付订金]
        UC10[办理取消]
        UC11[查看旅游团]
        UC12[新建旅游团]

        %% 路线管理用例
        UC13[管理路线]
        UC14[公开价格]
        UC15[查看价格历史]
        UC16[管理旅游团]
        UC17[取消旅游团]

        %% 催款员工用例
        UC18[生成交款单]
        UC19[打印交款单]
        UC20[记录余额到账]

        %% 会计用例
        UC21[生成财务导出]
        UC22[查看财务数据]

        %% 公共用例
        UC23[登录系统]
        UC24[退出登录]
    end

    %% 角色
    Tourist[👤 游客]
    Receptionist[👤 前台接待]
    RouteManager[👤 路线管理]
    Collector[👤 催款员工]
    Accountant[👤 会计]

    %% 游客关联
    Tourist --> UC1
    Tourist --> UC2
    Tourist --> UC3
    Tourist --> UC4
    Tourist --> UC5

    %% 前台接待关联
    Receptionist --> UC6
    Receptionist --> UC7
    Receptionist --> UC8
    Receptionist --> UC9
    Receptionist --> UC10
    Receptionist --> UC11
    Receptionist --> UC12
    Receptionist --> UC23
    Receptionist --> UC24

    %% 路线管理关联
    RouteManager --> UC13
    RouteManager --> UC14
    RouteManager --> UC15
    RouteManager --> UC16
    RouteManager --> UC17
    RouteManager --> UC11
    RouteManager --> UC23
    RouteManager --> UC24

    %% 催款员工关联
    Collector --> UC18
    Collector --> UC19
    Collector --> UC20
    Collector --> UC23
    Collector --> UC24

    %% 会计关联
    Accountant --> UC21
    Accountant --> UC22
    Accountant --> UC23
    Accountant --> UC24

    %% 用例关系
    UC3 -.->|include| UC5
    UC10 -.->|extend| UC8
    UC12 -.->|include| UC13
    UC16 -.->|include| UC13
    UC18 -.->|include| UC7
```

### 1.2 用例详细描述

| 用例 | 角色 | 前置条件 | 后置条件 |
|---|---|---|---|
| 浏览旅游团 | 游客 | 无 | 展示开放报名的旅游团列表 |
| 在线提交申请 | 游客 | 旅游团状态为"开放报名"，未超截止日期，有名额 | 创建申请记录，状态为"待录入参加者" |
| 录入参加者信息 | 游客 | 申请存在且状态为"待录入" | 参加者记录已创建 |
| 新建申请 | 前台接待 | 已登录，有接待权限 | 同上，但 created_by 指向员工 |
| 支付订金 | 前台接待 | 申请存在，订金未付 | 订金已付，记录支付时间 |
| 办理取消 | 前台接待 | 申请存在，未被取消 | 生成取消记录和退款信息 |
| 管理路线 | 路线管理 | 已登录，有路线管理权限 | 路线信息已更新 |
| 公开价格 | 路线管理 | 路线价格未公开 | 价格公开，生成价格历史记录 |
| 生成交款单 | 催款员工 | 前日有已完成申请 | 生成交款单，计算余额和支付期限 |
| 记录余额到账 | 催款员工 | 交款单存在，未支付 | 标记已支付 |
| 生成财务导出 | 会计 | 前日有交易数据 | 导出数据已保存 |

---

## 2. 类图建模

### 2.1 领域模型类图

```mermaid
classDiagram
    direction TB

    class User {
        +int id
        +str username
        +str password
        +str role <<receptionist|collector|accountant|route_manager>>
        +str name
        +str phone
    }

    class Route {
        +int id
        +str name
        +str description
        +bool is_active
        +Decimal adult_price
        +Decimal child_price
        +JSON discount_info
        +bool price_published
        +datetime created_at
        +datetime updated_at
    }

    class PriceHistory {
        +int id
        +Decimal adult_price
        +Decimal child_price
        +JSON discount_info
        +datetime published_at
        +datetime changed_at
    }

    class TourGroup {
        +int id
        +str code
        +date departure_date
        +date application_deadline
        +int max_capacity
        +Decimal adult_price
        +Decimal child_price
        +JSON discount_info
        +str status <<open|full|departed|cancelled>>
        +datetime created_at
        +datetime updated_at
    }

    class Application {
        +int id
        +str name
        +str gender
        +date birth_date
        +str phone
        +str address
        +str email
        +str postal_code
        +str emergency_contact_name
        +str emergency_relation
        +str emergency_address
        +str emergency_phone
        +int adult_count
        +int child_count
        +Decimal total_price
        +Decimal deposit_ratio
        +Decimal deposit_amount
        +bool deposit_paid
        +datetime deposit_paid_at
        +str status <<pending_participants|completed|cancelled>>
        +datetime created_at
        +datetime updated_at
    }

    class Participant {
        +int id
        +str name
        +str gender
        +date birth_date
        +str phone
        +str address
        +str email
        +str postal_code
        +bool is_applicant
        +str status <<active|cancelled>>
    }

    class Cancellation {
        +int id
        +str type <<participant|application>>
        +Decimal total_paid
        +Decimal fee_rate
        +Decimal fee_amount
        +Decimal refund_amount
        +datetime cancelled_at
    }

    class BalanceNotice {
        +int id
        +str notice_code
        +Decimal balance_amount
        +date due_date
        +datetime generated_at
        +datetime printed_at
        +bool is_paid
        +datetime paid_at
    }

    class FinancialExport {
        +int id
        +date export_date
        +JSON data
        +datetime created_at
    }

    %% Relationships
    Route "1" --> "*" PriceHistory : 价格变更
    Route "1" --> "*" TourGroup : 属于
    TourGroup "1" --> "*" Application : 包含
    Application "1" --> "*" Participant : 拥有
    Application "1" --> "*" Cancellation : 产生
    Application "1" --> "*" BalanceNotice : 生成
    User "1" --> "*" Application : 录入(created_by)
    User "1" --> "*" Cancellation : 操作(recorded_by)
    User "1" --> "*" BalanceNotice : 打印(printed_by)
    Cancellation "0..1" --> "1" Participant : 涉及
```

### 2.2 类职责说明

| 类 | 职责 | 关键约束 |
|---|---|---|
| User | 系统用户认证与角色管理 | role ∈ {receptionist, collector, accountant, route_manager} |
| Route | 旅游路线的定义与定价 | 价格公开后不可直接修改，需通过 PriceHistory |
| PriceHistory | 价格变更的完整审计轨迹 | 每次公开操作生成一条记录 |
| TourGroup | 具体出发日期的旅游团 | code 唯一；出发日期 > 截止日期 |
| Application | 游客的旅游申请 | deposit_paid 为 Bool；状态机驱动 |
| Participant | 申请的每个参加者 | is_applicant 标识责任人；责任人取消时需指定新责任人 |
| Cancellation | 取消操作的完整记录 | 手续费根据距出发日期天数阶梯计算 |
| BalanceNotice | 尾款催缴单 | 自动生成，打印/支付独立追踪 |
| FinancialExport | 每日财务数据快照 | JSON 格式存储，包含订金和余额支付明细 |

---

## 3. 状态图建模

### 3.1 旅游申请(Application)状态机

```mermaid
stateDiagram-v2
    [*] --> 待录入参加者 : 提交申请

    state 待录入参加者 {
        [*] --> 等待录入
        等待录入 --> 可完成 : 全部参加者录入完毕
        --
        录入参加者 : 在线录入参加者信息
        支付订金 : 前台标记订金已付
    }

    待录入参加者 --> 已完成 : 确认完成\n(参加者齐备)
    待录入参加者 --> 已取消 : 全单取消
    已完成 --> 已取消 : 全单取消\n(含手续费计算)

    已取消 --> [*]
    已完成 --> [*]
```

### 3.2 旅游团(TourGroup)状态机

```mermaid
stateDiagram-v2
    [*] --> 开放报名 : 创建旅游团

    开放报名 --> 名额已满 : 报名人数 ≥ 上限
    开放报名 --> 已出发 : 到达出发日期
    开放报名 --> 已取消 : 路线管理员取消

    名额已满 --> 已出发 : 到达出发日期
    名额已满 --> 已取消 : 路线管理员取消

    已出发 --> [*]
    已取消 --> [*]
```

### 3.3 参加者(Participant)状态机

```mermaid
stateDiagram-v2
    [*] --> 有效 : 录入参加者
    有效 --> 已取消 : 参加者取消\n(前台办理)
    已取消 --> [*]
```

### 3.4 交款单(BalanceNotice)状态机

```mermaid
stateDiagram-v2
    [*] --> 未打印 : 系统生成
    未打印 --> 已打印 : 催款员打印
    已打印 --> 已支付 : 余额到账
    未打印 --> 已支付 : 余额到账\n(跳过打印)

    已支付 --> [*]
```

---

## 4. 顺序图建模

### 4.1 游客在线提交申请

```mermaid
sequenceDiagram
    actor T as 游客
    participant P as 前端(Portal)
    participant API as 后端API
    participant DB as 数据库

    T->>P: 浏览旅游团
    P->>API: GET /api/portal/tour-groups/
    API->>DB: 查询 status=open 的旅游团
    DB-->>API: TourGroup列表
    API-->>P: 返回旅游团数据
    P-->>T: 展示旅游团卡片

    T->>P: 选择旅游团
    P->>API: GET /api/portal/tour-groups/:id/
    API-->>P: 旅游团详情

    T->>P: 填写申请表单并提交
    P->>API: POST /api/portal/applications/
    API->>API: 校验截止日期
    API->>API: 校验剩余名额
    API->>DB: 计算总价与订金
    API->>DB: INSERT Application
    API->>DB: INSERT Participant(责任人)
    DB-->>API: 创建成功
    API-->>P: 返回申请ID和费用信息
    P-->>T: 展示申请成功页面\n提示尽快支付订金
```

### 4.2 前台办理取消（参加者取消）

```mermaid
sequenceDiagram
    actor R as 前台接待
    participant UI as 前端(Admin)
    participant API as 后端API
    participant DB as 数据库

    R->>UI: 输入申请ID
    UI->>API: GET /api/applications/:id/
    API->>DB: 查询申请+参加者
    DB-->>API: Application + Participants
    API-->>UI: 申请详情

    R->>UI: 选择"参加者取消"\n选择具体参加者
    UI->>API: POST /api/cancellations/
    API->>API: 校验权限(前台接待)
    API->>API: 校验申请状态

    alt 取消的是责任人
        API->>API: 校验新责任人已指定
        API->>DB: 原责任人 is_applicant=False
        API->>DB: 新责任人 is_applicant=True
    end

    API->>API: 计算已支付总额
    API->>API: 计算手续费率\n(距出发日期: >30天=0%, 10-30天=20%, 1-10天=50%, <1天=100%)
    API->>API: 计算手续费与退款

    API->>DB: UPDATE Participant status=cancelled
    API->>DB: INSERT Cancellation
    DB-->>API: 创建成功
    API-->>UI: 返回取消记录(手续费、退款)
    UI-->>R: 展示取消结果
```

### 4.3 催款员生成并处理交款单

```mermaid
sequenceDiagram
    actor C as 催款员工
    participant UI as 前端(Admin)
    participant API as 后端API
    participant DB as 数据库

    C->>UI: 点击"生成交款单"
    UI->>API: POST /api/balance-notices/generate/
    API->>API: 校验权限(催款员工)

    API->>DB: 查询昨日完成且未生成交款单的申请
    DB-->>API: Application列表

    loop 每个待催款申请
        API->>API: 计算余额 = 总价 - 已付订金
        alt 余额 > 0
            API->>API: 计算支付期限
            API->>API: 生成交款单编号 BN-YYYYMMDD-NNN
            API->>DB: INSERT BalanceNotice
        end
    end

    API-->>UI: 返回生成数量

    C->>UI: 浏览交款单列表
    UI->>API: GET /api/balance-notices/
    API-->>UI: 交款单列表

    C->>UI: 点击"打印"
    UI->>API: POST /api/balance-notices/:id/print/
    API->>DB: UPDATE printed_at, printed_by
    API-->>UI: 标记已打印

    C->>UI: 点击"记录到账"
    UI->>API: POST /api/balance-notices/:id/pay/
    API->>DB: UPDATE is_paid=True, paid_at=now
    API-->>UI: 余额支付已记录
```

### 4.4 路线管理公开价格

```mermaid
sequenceDiagram
    actor RM as 路线管理
    participant UI as 前端(Admin)
    participant API as 后端API
    participant DB as 数据库

    RM->>UI: 编辑路线价格
    UI->>API: PUT /api/routes/:id/
    API->>DB: UPDATE Route (adult_price, child_price)
    API-->>UI: 路线已更新

    RM->>UI: 点击"公开价格"
    UI->>API: POST /api/routes/:id/publish-price/
    API->>DB: INSERT PriceHistory\n(记录当前价格快照)
    API->>DB: UPDATE Route.price_published=True
    API-->>UI: 价格已公开

    Note over RM,DB: 公开后价格不可修改\n确保财务数据一致
```

---

## 5. 活动图建模

### 5.1 旅游申请全流程

```mermaid
flowchart TD
    Start([开始]) --> Browse[浏览开放旅游团]
    Browse --> Select[选择旅游团]
    Select --> FillForm[填写申请表单]
    FillForm --> ValidDate{未超截止日期?}
    ValidDate -->|否| Fail1[提示: 已超过申请截止日期]
    ValidDate -->|是| ValidCap{有名额?}
    ValidCap -->|否| Fail2[提示: 名额不足]
    ValidCap -->|是| CalcPrice[计算团费与订金]
    CalcPrice --> CreateApp[创建申请\n状态: 待录入参加者]
    CreateApp --> CreateParticipant[创建责任人参加者]
    CreateParticipant --> PayDeposit{支付订金?}
    PayDeposit -->|是| MarkPaid[标记订金已付]
    PayDeposit -->|否| WaitPay[等待支付]
    MarkPaid --> EnterParticipants[录入其余参加者]
    WaitPay --> EnterParticipants

    EnterParticipants --> AllEntered{全部参加者已录入?}
    AllEntered -->|否| ContinueEnter[继续录入]
    ContinueEnter --> AllEntered
    AllEntered -->|是| Complete[完成申请\n状态: 已完成]

    Complete --> GenNotice[系统生成交款单\n(催款员工操作)]
    GenNotice --> PayBalance{支付余额?}
    PayBalance -->|是| MarkBalPaid[标记余额已付]
    PayBalance -->|否| WaitBal[等待支付]
    MarkBalPaid --> End([结束])
    WaitBal --> End

    Fail1 --> End
    Fail2 --> End
```

### 5.2 取消手续费计算流程

```mermaid
flowchart TD
    CancelStart([取消请求]) --> CheckType{取消类型?}
    CheckType -->|参加者取消| SelectParticipant[选择参加者]
    SelectParticipant --> CheckApplicant{是责任人?}
    CheckApplicant -->|是| SelectNew[指定新责任人]
    SelectNew --> ValidateNew{新责任人有效?}
    ValidateNew -->|否| Error1[提示: 新责任人无效]
    ValidateNew -->|是| TransferRole[转移责任人角色]
    CheckApplicant -->|否| CalcFee
    TransferRole --> CalcFee

    CheckType -->|全单取消| CalcFee

    CalcFee[计算手续费]
    CalcFee --> CalcDays{days = 出发日期 - 今天}
    CalcDays -->|> 30天| Rate0[手续费率 = 0%]
    CalcDays -->|10-30天| Rate20[手续费率 = 20%]
    CalcDays -->|1-10天| Rate50[手续费率 = 50%]
    CalcDays -->|< 1天| Rate100[手续费率 = 100%]

    Rate0 --> CalcRefund
    Rate20 --> CalcRefund
    Rate50 --> CalcRefund
    Rate100 --> CalcRefund

    CalcRefund[退款 = 已支付总额 - 手续费]
    CalcRefund --> CreateCancel[创建取消记录]
    CreateCancel --> UpdateStatus[更新参加者/申请状态]
    UpdateStatus --> CancelEnd([结束])
```

---

## 6. 部署与架构

### 6.1 系统架构概览

```mermaid
graph TB
    subgraph 前端层
        AdminUI[Vue3 后台管理\nElement Plus]
        PortalUI[Vue3 游客门户\nElement Plus]
    end

    subgraph API层
        DRF[Django REST Framework]
        Auth[Session Auth]
        Permission[角色权限控制]
    end

    subgraph 业务层
        Accounts[用户管理]
        Routes[路线管理]
        Tours[旅游团管理]
        Apps[申请管理]
        Docs[单据管理]
        Cancel[取消管理]
        Finance[财务管理]
    end

    subgraph 数据层
        SQLite[(SQLite)]
    end

    AdminUI --> DRF
    PortalUI --> DRF
    DRF --> Auth
    DRF --> Permission
    DRF --> Accounts
    DRF --> Routes
    DRF --> Tours
    DRF --> Apps
    DRF --> Docs
    DRF --> Cancel
    DRF --> Finance
    Accounts --> SQLite
    Routes --> SQLite
    Tours --> SQLite
    Apps --> SQLite
    Docs --> SQLite
    Cancel --> SQLite
    Finance --> SQLite
```

---

## 7. 数据字典摘要

| 实体 | 核心字段 | 状态字段 | 金额字段 |
|---|---|---|---|
| User | username, role, name, phone | — | — |
| Route | name, is_active, price_published | is_active | adult_price, child_price |
| TourGroup | code, departure_date, max_capacity | status(open/full/departed/cancelled) | adult_price, child_price |
| Application | name, adult_count, child_count | status(pending/completed/cancelled) | total_price, deposit_amount |
| Participant | name, is_applicant | status(active/cancelled) | — |
| Cancellation | type | — | total_paid, fee_rate, fee_amount, refund_amount |
| BalanceNotice | notice_code, due_date | is_paid | balance_amount |
| FinancialExport | export_date | — | data(JSON) |

---

## 8. 关键业务规则

| 规则 | 描述 |
|---|---|
| **订金比例** | 距出发日 ≥60天: 10%; 30-60天: 20%; <30天: 100% |
| **取消手续费** | 距出发日 >30天: 0%; 10-30天: 20%; 1-10天: 50%; <1天: 100% |
| **责任人转移** | 取消责任人参加者时，必须指定另一活跃参加者为新责任人 |
| **名额校验** | 报名时累加所有非取消申请的人数，不得超过 max_capacity |
| **价格保护** | 价格公开(published)后不可修改，通过 PriceHistory 追踪变更 |
| **交款单生成** | 仅针对前日变为"已完成"的申请；余额=总价-已付订金；余额≤0则跳过 |
| **财务导出** | 每日快照：包含前日的订金支付 + 余额到账记录 |
