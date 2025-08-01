# 🔄 Auto Start/Stop EC2 Instances using AWS Lambda and CloudWatch

This project automates the **start** and **stop** of EC2 instances using **AWS Lambda functions**, scheduled via **CloudWatch Events (EventBridge)**.

---

## ✅ Services Used
- **EC2**: Virtual machines
- **Lambda**: Serverless automation functions
- **IAM**: Role-based access
- **CloudWatch Events (EventBridge)**: Cron-style triggers

---

## ⚙️ How It Works
1. Two Lambda functions are created: one to **start** and one to **stop** EC2 instances.
2. IAM role is attached to grant permission to start/stop EC2.
3. CloudWatch Events trigger the functions on a schedule (e.g., Mon-Fri, 9AM/7PM IST).

---

## 🛠️ Setup Instructions

### 1. Launch EC2
- Create an EC2 instance and note its Instance ID (e.g., `i-0123456789abcdef0`).

### 2. Create IAM Role
- Role Name: `LambdaEC2SchedulerRole`
- Attach policies:
  - `AmazonEC2FullAccess` *(or minimal custom policy for start/stop actions)*
  - `CloudWatchLogsFullAccess`

### 3. Create Lambda Functions
#### `start_ec2_instance`
- Uses `lambda_start_instance.py`
- Starts the instance.

#### `stop_ec2_instance`
- Uses `lambda_stop_instance.py`
- Stops the instance.

### 4. Create CloudWatch Rules
- **Start at 9AM IST**: `cron(30 3 ? * MON-FRI *)` (UTC)
- **Stop at 7PM IST**: `cron(30 13 ? * MON-FRI *)` (UTC)
- Set Lambda as the **target**.

---

## 📌 Cron Schedule Reference
| IST Time | UTC Cron Expression          |
|----------|------------------------------|
| 9:00 AM  | `cron(30 3 ? * MON-FRI *)`   |
| 7:00 PM  | `cron(30 13 ? * MON-FRI *)`  |

---

## 🧪 Manual Testing

1. Go to Lambda Console.
2. Click **Test** > Configure test event (empty `{}`).
3. Click **Invoke**.
4. Check EC2 status in EC2 dashboard.

---

## 📂 Folder Structure
