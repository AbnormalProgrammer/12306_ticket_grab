#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
12306车票查询功能模块
"""

import requests
import json

def query_trains(date, from_station, to_station):
    """
    查询车次信息
    
    Args:
        date (str): 查询日期，格式为'YYYY-MM-DD'
        from_station (str): 出发站
        to_station (str): 到达站
    
    Returns:
        list: 车次信息列表
    """
    # 实现真实的12306查询逻辑
    url = 'https://kyfw.12306.cn/otn/leftTicket/query'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
    params = {
        'leftTicketDTO.train_date': date,
        'leftTicketDTO.from_station': from_station,
        'leftTicketDTO.to_station': to_station,
        'purpose_codes': 'ADULT'
    }
    
    # 注意：12306的SSL证书可能需要特殊处理
    # 在生产环境中，应该正确安装和验证SSL证书
    # 这里为了简化，暂时设置verify=False，但在实际使用中应该正确处理SSL证书
    response = requests.get(url, params=params, headers=headers, verify=False)
    data = response.json()
    
    trains = []
    if data['status'] and 'data' in data and 'result' in data['data']:
        for item in data['data']['result']:
            # 解析车次信息
            train_info = item.split('|')
            train = {
                'train_number': train_info[3],
                'from_station': from_station,
                'to_station': to_station,
                'start_time': train_info[8],
                'end_time': train_info[9]
            }
            trains.append(train)
    
    return trains