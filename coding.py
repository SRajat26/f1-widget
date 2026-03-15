#TODO:
#   Figure out next race
#   Create a new table of next race
#   Present the next race table



import fastf1
from datetime import date
import pandas as pd
session = fastf1.get_session(2021, 7, 'Q')
#print(session)
# print(session.date)
# print(session.event)
# session.load()
# print(session.results)

# event = fastf1.get_event(2021, 7)
# print(event)
# print(event['RoundNumber'])

schedule= fastf1.get_event_schedule(2026)
# print(schedule)
# gp_12 = schedule.get_event_by_round(12)
# gp_12['Country']
# gp_austin = schedule.get_event_by_name('Austin')
# gp_austin['Country']

# print(schedule.columns)
# print(schedule)

# dates= schedule['Session5Date']
# roundno=-1
# for i in range(0, dates.size):
#     if(pd.isna(dates[i])):
#         continue
#     else:
#         roundno=i+1
#         break

# print(roundno)

event= fastf1.get_event(2026, 2)
print(event)