
# to download the weather file to be used for excelInterface from PSA 

import pandas as pd    


# We need to take the below information from excel interface (for demonstration, used some values)
lat = '37.6142'
lon = '-101.2989'
year = '2016'  # this is the last year up to which the data needs to be downloaded, for test perpose 2016, the first year will be 2015, so 2015 to 2016
climateID = "climateID" # this should come from excelinterface
weatherID = "weatherID" # this should come from excelinterface

#url: 
url = "https://weather.covercrop-data.org/hourly?lat="+lat+"&lon="+lon+"&start=2015-1-1&end="+year+"-12-31&attributes=air_temperature,relative_humidity,wind_speed,shortwave_radiation,precipitation&output=csv&options=predicted"
        
#data
data = pd.read_csv(url,storage_options={'User-Agent':'Mozilla/5.0'})
# print(data)
# Save to CSV for test
#csv_file_name = 'PSA_data.csv'
#data.to_csv(csv_file_name, index=False)

print(f"Data downloaded successfully.")
# Convert 'date' column to datetime format
data['date'] = pd.to_datetime(data['date'])

# Extract Julian day and hour as integers
data['jday'] = data['date'].dt.dayofyear
data['Hour'] = data['date'].dt.hour

#rename columns
data.rename(columns={"air_temperature":"temperature",
                     "relative_humidity":"RH",
                     "wind_speed":"wind",
                     "shortwave_radiation":"Srad",
                     "precipitation":"rain"}, 
            inplace=True)


# Convert solar radiation
data['Srad'] = data['Srad'] * 3600 / 1000000
# Convert rh to percentage
data['RH'] = data['RH'] * 100
 


# WeatherForExcelInt needs a colum for 'climateID' and 'weatherID'
WeatherForExcelInt = pd.DataFrame({
    'climateID': [climateID] * len(data),
    'weatherID': [weatherID] * len(data)
})


#selected columns from 'data'  to WeatherForExcelInt
WeatherForExcelInt['jday'] = data['jday']
WeatherForExcelInt['date'] = data['date'].dt.strftime('%Y-%m-%d')  # Convert datetime to string format for CSV
WeatherForExcelInt['Hour'] = data['Hour']
WeatherForExcelInt['Srad'] = data['Srad']
WeatherForExcelInt['wind'] = data['wind']
WeatherForExcelInt['RH'] = data['RH']
WeatherForExcelInt['rain'] = data['rain']
WeatherForExcelInt['temperature'] = data['temperature']


#empty columns tmax, tmin, and CO2
WeatherForExcelInt['tmax'] = ''   # this is for daily data 
WeatherForExcelInt['tmin'] = ''  
WeatherForExcelInt['CO2'] = ''   

ColOrder = ['climateID','weatherID','jday','date','Hour','Srad',
                                      'wind','RH','rain','tmax','tmin','temperature','CO2']
WeatherForExcelInt = WeatherForExcelInt[ColOrder]
# Save to CSV
file_name = 'weatherInput.csv'
WeatherForExcelInt.to_csv(file_name, index=False)
print(f"Data saved to '{file_name}' successfully.")


