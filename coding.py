import fastf1
session = fastf1.get_session(2021, 7, 'Q')
# print(session.name)
# print(session.date)
# print(session.event)
session.load()
print(session.results)

# event = fastf1.get_event(2021, 7)
# print(event)
# print(event['RoundNumber'])

# schedule= fastf1.get_event_schedule(2026)
# print(schedule)
# gp_12 = schedule.get_event_by_round(12)
# gp_12['Country']
# gp_austin = schedule.get_event_by_name('Austin')
# gp_austin['Country']