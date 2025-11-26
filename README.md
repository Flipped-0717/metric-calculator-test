# Metric Calculator Test

这是一个简单的 Metric 计算器库，原代码存在一些问题导致部分测试用例失败。已经修复了这些问题，包括输入验证、错误处理和边界情况处理，确保所有测试都能通过。

## 当前问题（已修复）
1. 缺少输入验证 → 已增加类型检查和非法输入处理
2. 没有错误处理 → 对空列表、长度不一致、非数字输入进行了处理
3. 部分边界情况未处理 → 空列表返回 `None`，长度不一致返回 `None`（避免报错）
4. 测试用例失败 → 已修复代码逻辑，保证 pytest 全通过

## 修复后的行为
- `calculate_mean(data)`  
  - 空列表返回 `None`  
  - 输入必须为数字列表  
- `calculate_accuracy(y_true, y_pred)`  
  - 空列表或长度不一致返回 `None`  
  - 输入必须为列表  
- `add_metric(name, value)`  
  - `name` 必须是字符串，`value` 必须是数字  
- `get_results()`  
  - 返回所有已记录指标

## 任务要求
1. **修复代码问题**：参考 `calculator.py` 已修复版本，保证所有测试通过
2. **遵循代码规范**：保持代码清晰、可读
3. **使用 Git 规范**：
   - Fork 本仓库到你自己的 GitHub 账户
   - 创建功能分支 `fix/metric-calculator`
   - 提交更改，确保提交信息清晰明确
   - 创建 Pull Request 到原仓库

## 环境要求
- Python 3.10

## 开始任务

### 第一步：获取代码
```bash
# Fork 本仓库到你自己的 GitHub 账户，然后克隆到本地
git clone https://github.com/Flipped-0717/metric-calculator-test.git
cd metric-calculator-test
