from matplotlib import pyplot as plt , dates as mdates
from scipy import stats
import numpy as np
import pandas as pd


#Get Data
btcDf = pd.read_csv('BTC-USD.csv')

#Extracting Date Array
btcDateArray = np.array(btcDf['Date'])



#Close Variables
btcCloseArray = np.array(btcDf['Close'])
btcCloseMean = btcCloseArray.mean()
btcCloseMedian = np.median(btcCloseArray)

btcCloseVar = btcCloseArray.var()
btcCloseStd = btcCloseArray.std()



#Open Variables
btcOpenArray = np.array(btcDf['Open'])
btcOpenMean = btcOpenArray.mean()

btcOpenVar = btcOpenArray.var()
btcOpenStd = btcOpenArray.std()



#Volume Variables
btcVolumeArray = np.array(btcDf['Volume'])
btcVolumeMean = btcVolumeArray.mean()

btcVolumeVar = btcVolumeArray.var()
btcVolumeStd = btcVolumeArray.std()



#High Variables
btcHighArray = np.array(btcDf['High'])
btcHighMean = btcHighArray.mean()

btcHighVar = btcHighArray.var()
btcHighStd = btcHighArray.std()



#Low Variables
btcLowArray = np.array(btcDf['Low'])
btcLowMean = btcLowArray.mean()

btcLowVar = btcLowArray.var()
btcLowStd = btcLowArray.std()




def showCloseInfo():
    print(f"BTC-Close Min: {btcCloseArray.min()}")
    print(f"BTC-Close Max: {btcCloseArray.max()}")
    print(f"BTC-Close Mean: {btcCloseMean}")
    print(f"BTC-Close Var: {btcCloseVar}")
    print(f"BTC-Close Std: {btcCloseStd}")
    print(f"BTC-Close hmean: {stats.hmean(btcCloseArray)}")
    print(f"BTC-Close Mode: {stats.mode(btcCloseArray)}")
    print(f"BTC-Close Median: {np.median(btcCloseArray)}")


def showOpenInfo():
    print(f"BTC-Open Min: {btcOpenArray.min()}")
    print(f"BTC-Open Max: {btcOpenArray.max()}")
    print(f"BTC-Open Mean: {btcOpenMean}")
    print(f"BTC-Open Var: {btcOpenVar}")
    print(f"BTC-Open Std: {btcOpenStd}")
    print(f"BTC-Open hmean: {stats.hmean(btcOpenArray)}")
    print(f"BTC-Open Mode: {stats.mode(btcOpenArray)}")
    print(f"BTC-Open Median: {np.median(btcOpenArray)}")


def showHighInfo():
    print(f"BTC-High Min: {btcHighArray.min()}")
    print(f"BTC-High Max: {btcHighArray.max()}")
    print(f"BTC-High Mean: {btcHighMean}")
    print(f"BTC-High Var: {btcHighVar}")
    print(f"BTC-High Std: {btcHighStd}")
    print(f"BTC-High hmean: {stats.hmean(btcHighArray)}")
    print(f"BTC-High Mode: {stats.mode(btcHighArray)}")
    print(f"BTC-High Median: {np.median(btcHighArray)}")


def showLowInfo():
    print(f"BTC-Low Min: {btcLowArray.min()}")
    print(f"BTC-Low Max: {btcLowArray.max()}")
    print(f"BTC-Low Mean: {btcLowMean}")
    print(f"BTC-Low Var: {btcLowVar}")
    print(f"BTC-Low Std: {btcLowStd}")
    print(f"BTC-Low hmean: {stats.hmean(btcLowArray)}")
    print(f"BTC-Low Mode: {stats.mode(btcLowArray)}")
    print(f"BTC-Low Median: {np.median(btcLowArray)}")


def showVolumeInfo():
    print(f"BTC-Volume Min: {btcVolumeArray.min()}")
    print(f"BTC-Volume Max: {btcVolumeArray.max()}")
    print(f"BTC-Volume Mean: {btcVolumeMean}")
    print(f"BTC-Volume Var: {btcVolumeVar}")
    print(f"BTC-Volume Std: {btcVolumeStd}")
    print(f"BTC-Volume hmean: {stats.hmean(btcVolumeArray)}")
    print(f"BTC-Volume Mode: {stats.mode(btcVolumeArray)}")
    print(f"BTC-Volume Median: {np.median(btcVolumeArray)}")


def showPlot():
    fig, ax = plt.subplots(figsize=(8,5))
    fig.canvas.manager.set_window_title('BTC - Close Mohammad Mahdi Hosseini')

    plt.plot(btcDateArray, btcCloseArray, label='BTC - Close', color='gold')
    plt.hlines(btcCloseMean, btcDateArray[0], btcDateArray[-1], color='green', linestyle='dashed',
               label=f'BTC - Close Mean ({int(btcCloseMean)})', )
    plt.hlines(np.median(btcCloseArray), btcDateArray[0], btcDateArray[-1], color='black', linestyle='dotted',
               label=f'BTC - Close Median ({int(btcCloseMedian)})')

    ax.xaxis.set_major_locator(mdates.YearLocator(month=6))
    fig.autofmt_xdate()


    plt.title('BTC - Close (Date)')
    plt.xlabel('Date')
    plt.ylabel('BTC - Close')
    plt.legend()
    plt.show()


def showDfInfo():
    print(btcDf.info())