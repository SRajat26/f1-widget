import fastf1
import datetime
import pandas as pd

#today= datetime.datetime.now(datetime.timezone.utc)
today= datetime.date.today()
# print(today)

schedule= fastf1.get_event_schedule(today.year)
schedule['RaceDay']= schedule['EventDate'].dt.date
#print(schedule)
# print(schedule['RaceDay'])

def getNextRaceDetails():
    for index in range (0,len(schedule)):
        event_date= schedule.loc[index, 'RaceDay']
        if  pd.isna(event_date) or event_date< today:
            continue
        else:
            dets= schedule.iloc[index]
            return dets['RaceDay'].year, dets['RoundNumber']
            break


def getEventDetails(year, roundno):
    event= fastf1.get_event(year, roundno)
    sessions=[]
    for sessionNo in range(1,6):
        sessions.append("Session"+str(sessionNo))
    EventDetails={}
    raceName= event.EventName
    for session in sessions:
        ses={}
        ses['name']= event[session]
        ses['date']= event[session+'Date']
        EventDetails[session]= ses
    return EventDetails, raceName

#getEventDetails(2026, 2)

def printDetails(year, roundno):
    details, raceName = getEventDetails(year, roundno)
    print(raceName)
    print("=============================")
    for sessionNo in details:
        print(sessionNo)
        session= details[sessionNo]
        print("Session Name: \t"+ str(session['name']))
        print("Session Date: \t"+ str(session['date']))
        print("-------------------------")


def printNextRaceDetails():
    raceYear, roundno= getNextRaceDetails()
    printDetails(raceYear, roundno)

printNextRaceDetails()