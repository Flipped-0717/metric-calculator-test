class MetricCalculator:
    def __init__(self):
        self.results = []

    def calculate_mean(self, data):
        """
        计算列表的平均值
        空列表返回 None
        只接受数值列表
        """
        if not isinstance(data, list):
            raise TypeError("Input must be a list of numbers.")
        if not data:  # 空列表返回 None
            return None
        if not all(isinstance(x, (int, float)) for x in data):
            raise ValueError("All elements in data must be int or float.")
        return sum(data) / len(data)

    def calculate_accuracy(self, y_true, y_pred):
        """
        计算准确率
        空列表或长度不一致返回 None
        只接受列表类型
        """
        if not isinstance(y_true, list) or not isinstance(y_pred, list):
            raise TypeError("y_true and y_pred must be lists.")
        if not y_true or not y_pred or len(y_true) != len(y_pred):
            return None
        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)

    def add_metric(self, name, value):
        """
        添加指标记录
        name 必须是字符串，value 必须是数字
        """
        if not isinstance(name, str):
            raise TypeError("Metric name must be a string.")
        if not isinstance(value, (int, float)):
            raise TypeError("Metric value must be int or float.")
        self.results.append((name, value))

    def get_results(self):
        """返回所有指标记录"""
        return self.results
