#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
12306抢票软件主程序入口
"""

import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QLocale, Qt
from gui import TicketGrabGUI


def main():
    # 设置中文本地化
    QLocale.setDefault(QLocale(QLocale.Chinese, QLocale.China))
    app = QApplication(sys.argv)
    # 设置应用程序的全局字体和语言
    app.setApplicationName("12306抢票软件")
    window = TicketGrabGUI()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()