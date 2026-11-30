import datetime

from django.db import models
from django.utils import timezone

# Create your models here.


class Question(models.Model):
    question_text = models.CharField(max_length=100)
    # 设置问题的名称或内容
    pub_date = models.DateTimeField("date published")
    #发布时间，英文写着

    def was_published_recently(self):
        now = timezone.now()
        return now - datetime.timedelta(days=1) <= self.pub_date <= now
    def __str__(self):
        return self.question_text

class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE) 
    # 与Question建立关系并且级联删除
    choice_text = models.CharField(max_length=100)  
    # 选项名称
    votes = models.IntegerField(default=0)  
    # 设置投票数，默认为0

    def __str__(self):
        return self.choice_text