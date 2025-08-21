# 12306抢票软件

这是一个使用Python3编写的12306抢票软件，具有GUI界面。

## 功能

- 通过GUI界面选择日期、出发点、目的地查询所有车次信息
- 自动抢票目标车次
- 用户友好的图形界面
- 真实的12306接口调用

## 安装

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

## 使用

```bash
# 运行程序
python3 main.py
```

## 项目结构

- `main.py`: 程序入口
- `gui.py`: GUI界面
- `ticket_query.py`: 车票查询功能
- `ticket_grab.py`: 自动抢票功能
- `requirements.txt`: 项目依赖

## GUI界面说明

- 通过图形界面输入出发地、目的地和日期
- 显示查询到的所有车次信息
- 可选择目标车次进行自动抢票