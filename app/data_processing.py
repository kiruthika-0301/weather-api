import pandas as pd

def data_process(file_Path):

    df=pd.read_csv(file_path)
    df.columns=df.columns.str.strip()
    df=df.rename(columns={
        "datetime_utc": "date",
        "_conds": "weather_condition",
        "_tempm": "temperature",
        "_hum": "humidity",
        "_pressurem": "pressure",
        "_heatindexm": "heat_index"
    })

    df = df[
        [
            "date",
            "weather_condition",
            "temperature",
            "humidity",
            "pressure",
            "heat_index"
        ]
    ]

    df["date"]=pd.to_datetime(df["date"],format="%Y%m%d-%H:%M")

    df.replace(-9999,pd.NA,inplace=True)

    df=df.where(pd.notnull(df),None)

    return df 
