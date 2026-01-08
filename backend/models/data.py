from tortoise import fields, models


class LightSensorData(models.Model):
    id = fields.IntField(pk=True)
    value = fields.FloatField()  # 假设光敏传感器数据是浮点型，可根据实际情况修改
    timestamp = fields.DatetimeField()
    flag=fields.BooleanField(default=False)