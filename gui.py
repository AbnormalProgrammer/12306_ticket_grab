#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
12306抢票软件GUI界面
"""

import sys
from PyQt5.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QTableWidget, QMessageBox, QTableWidgetItem, QApplication, QCalendarWidget
from PyQt5.QtCore import QDate, QLocale, Qt
from ticket_query import query_trains
from ticket_grab import grab_ticket


class TicketGrabGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        # 设置窗口标题和大小
        self.setWindowTitle('12306抢票软件')
        self.resize(800, 600)
        
        # 设置中文本地化
        locale = QLocale(QLocale.Chinese, QLocale.China)
        QLocale.setDefault(locale)
        
        # 创建控件
        self.from_label = QLabel('出发地:')
        self.from_input = QLineEdit()
        self.from_input.setText('海伦')
        
        self.to_label = QLabel('目的地:')
        self.to_input = QLineEdit()
        self.to_input.setText('哈尔滨')
        
        self.date_label = QLabel('日期:')
        self.date_input = QLineEdit()
        self.date_input.setText(QDate.currentDate().toString('yyyy-MM-dd'))
        # 设置文本框为只读
        self.date_input.setReadOnly(True)
        # 创建日历控件
        self.calendar = QCalendarWidget()
        self.calendar.setWindowFlags(Qt.Popup)
        self.calendar.setMinimumDate(QDate.currentDate())
        self.calendar.setSelectedDate(QDate.currentDate())
        # 设置中文本地化
        self.calendar.setLocale(QLocale(QLocale.Chinese, QLocale.China))
        self.calendar.clicked.connect(self.update_date)
        
        self.query_button = QPushButton('查询')
        self.query_button.clicked.connect(self.query_trains)
        # 连接文本框点击事件
        self.date_input.mousePressEvent = self.show_calendar
        
        self.train_table = QTableWidget(0, 5)
        self.train_table.setHorizontalHeaderLabels(['车次', '出发站', '到达站', '出发时间', '到达时间'])
        
        self.target_train_label = QLabel('目标车次:')
        self.target_train_input = QLineEdit()
        
        self.grab_button = QPushButton('抢票')
        self.grab_button.clicked.connect(self.grab_ticket)
        
        # 布局
        main_layout = QVBoxLayout()
        
        # 出发地、目的地、日期布局
        location_layout = QHBoxLayout()
        location_layout.addWidget(self.from_label)
        location_layout.addWidget(self.from_input)
        location_layout.addWidget(self.to_label)
        location_layout.addWidget(self.to_input)
        location_layout.addWidget(self.date_label)
        location_layout.addWidget(self.date_input)
        location_layout.addWidget(self.query_button)
        
        # 目标车次布局
        target_layout = QHBoxLayout()
        target_layout.addWidget(self.target_train_label)
        target_layout.addWidget(self.target_train_input)
        target_layout.addWidget(self.grab_button)
        
        # 添加到主布局
        main_layout.addLayout(location_layout)
        main_layout.addWidget(self.train_table)
        main_layout.addLayout(target_layout)
        
        self.setLayout(main_layout)
    
    def show_calendar(self, event):
        """显示日历控件"""
        # 获取文本框的全局位置
        global_pos = self.date_input.mapToGlobal(self.date_input.rect().bottomLeft())
        self.calendar.move(global_pos)
        self.calendar.show()
        
    def update_date(self):
        """更新日期显示"""
        selected_date = self.calendar.selectedDate()
        self.date_input.setText(selected_date.toString('yyyy-MM-dd'))
        self.calendar.hide()
        
    def query_trains(self):
        """查询车次信息"""
        from_station = self.from_input.text().strip()
        to_station = self.to_input.text().strip()
        date = self.date_input.text()
        
        if not from_station or not to_station:
            QMessageBox.warning(self, '警告', '请输入出发地和目的地')
            return
        
        try:
            trains = query_trains(date, from_station, to_station)
            self.display_trains(trains)
        except Exception as e:
            QMessageBox.critical(self, '错误', f'查询失败: {str(e)}')
    
    def display_trains(self, trains):
        """显示车次信息"""
        self.train_table.setRowCount(len(trains))
        for row, train in enumerate(trains):
            self.train_table.setItem(row, 0, QTableWidgetItem(train['train_number']))
            self.train_table.setItem(row, 1, QTableWidgetItem(train['from_station']))
            self.train_table.setItem(row, 2, QTableWidgetItem(train['to_station']))
            self.train_table.setItem(row, 3, QTableWidgetItem(train['start_time']))
            self.train_table.setItem(row, 4, QTableWidgetItem(train['end_time']))
    
    def grab_ticket(self):
        """抢票功能"""
        target_train = self.target_train_input.text().strip()
        if not target_train:
            QMessageBox.warning(self, '警告', '请输入目标车次')
            return
        
        try:
            result = grab_ticket(target_train)
            if result:
                QMessageBox.information(self, '成功', f'抢票成功: {target_train}')
            else:
                QMessageBox.warning(self, '失败', f'抢票失败: {target_train}')
        except Exception as e:
            QMessageBox.critical(self, '错误', f'抢票失败: {str(e)}')