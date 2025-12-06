import pandas as pd

df = pd.read_csv("data/clean_output/df.csv")

columns = df.columns.tolist()

meta_data = ['StartDate', 'EndDate', 'Status', 'IPAddress', 'Progress', 'Duration (in seconds)', 'Finished', 'RecordedDate', 'ResponseId', 'RecipientLastName', 'RecipientFirstName', 'RecipientEmail',
              'ExternalReference', 'LocationLatitude', 'LocationLongitude', 'DistributionChannel', 'UserLanguage']

data_columns = [col for col in columns if col not in meta_data]
data_columns.insert(0, 'ResponseId')

df_data = df[data_columns]
df_meta = df[meta_data]

df_meta['RecordedDate'] = pd.to_datetime(df_meta['RecordedDate'], errors='coerce').dt.date

