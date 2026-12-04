"""
CULMINATING ASSIGNMENT 3: Musical Note Detection

Create a program which detects the note being played from the given audio file based on its frequency.
It is up to you to employ an appropriate methodology to process the audio signal and detect the note.
The relevant data file is named "Guitar-note-1.wav" and is located in data > musical-notes.
In the same directory, we also provide a reference for the corresponding frequencies of each note.

Your code needs to be successful as well as sufficiently commented/documented to receive full credit.
We have provided a possible method for converting the .wav file to usable data below.
All file paths need to be relative and execute from this file's directory;
the Visual Studio Code setting "Python > Terminal: Execute in File Dir" 
must be enabled in File > Preferences > Settings.

See Canvas for additional requirements.
"""

from scipy.io import wavfile
from scipy.signal import find_peaks #needed imported on its own for some reason
import scipy.signal
import numpy as np
import matplotlib.pyplot as plt
from numpy.fft import fft, ifft #also needed to be imported seperately
import pandas as pd


notes = "../../data/musical-notes/note-frequencies-reference.csv"

path = "../../data/musical-notes/Guitar-note-1.wav" #E4
#path = "../../data/musical-notes/Guitar-note-2.wav" #sharp A2 flat
#path = "../../data/musical-notes/Guitar-note-3.wav" #A4
#path = "../../data/musical-notes/Guitar-note-4.wav" #A2
#path = "../../data/musical-notes/Guitar-note-5.wav" #C5

# Read WAV file (replace "None")
rate, signal = wavfile.read(path)


# Read CSV file
df = pd.read_csv(notes) #read notes data from csv file
df = df.drop(0) # Drop the first row subheadings that are strings

df["Frequency"] = df["Frequency"].astype(float) #convert the frequency column to float for calculations

note_names = df['Note'] 
note_freqs = df['Frequency']


def basic_calcs(signal, rate):  #the basic calculations needed for the rest of the functions

    sampling_period = 1 / rate

    time = np.arange(len(signal)) / rate    #find the time of each signal measurement
    N = len(signal)//2                      #get just the positive frequencies
    X = fft(signal)[:N]                     #get the length of the one sided plot

    fft_signal = np.fft.fftfreq(len(signal), sampling_period) #Computes the frequencies for the FFT signal over the sampling period

    return time, N, X, fft_signal

def peaks(X, signal, fft_signal):
    peaks, properties = find_peaks((np.abs(X)/len(signal))*2, height=100)   #find the magnitude peaks

    if len(peaks) ==0:
        raise IndexError("No peaks found")                                  #raise error if there are no peaks

    peak_freqs = fft_signal[peaks]                                          #match the magnitude peaks to frequencies

    return peak_freqs

def find_note(peaks):   #use find_peaks to find the peak frequencies in the FFT
    tolerance = 2       #nothing is perfectly exact so I needed some tolerance to find the correct note frequency

    real_note_freqs = peaks[0]  #take the first peak freq. as the real note freq. since thats the fundamental freq. and the rest are overtones

    real_note = df[(note_freqs - real_note_freqs).abs() <= tolerance]  #find the corresponding note name in the reference dataframe by checking for which note is within tolerance
    if len(real_note) ==0:                                             #might become an issue but I had no other ideas
        raise IndexError("Note outside tolerance")
    
    name = real_note['Note'] #get notes column

    return name.iloc[0]     #return just the note name


def lowpass(peak_freqs, signal):        #lowpass filter using butter
    filter_order = 4                    #how strong the filter is

    if peak_freqs[0] > 400:             #different signals need different cutoffs
        cutoff = peak_freqs[0]*2        #this ensures it's filtered roughly the same for different frequencies
    else:
        cutoff = peak_freqs[0]*4

    b, a = scipy.signal.butter(filter_order, cutoff, btype='lowpass', fs=rate)  #run butter to get the polynomials

    filtered = scipy.signal.filtfilt(b, a, signal)                              #filter the signal using the butter polynomials

    return filtered

def plot_time(time, signal):                                 #plot the signal in time domain
    plt.plot(time, signal, label='Guitar Note 1 Signal')
    plt.title("Guitar Note 1 Waveform")
    plt.xlabel('Time (s)')
    plt.ylabel('Signal Amplitude')
    plt.legend()
    plt.show()


def plot_time_period(time, signal, rate, processed, peak_freqs):   #plot the signal and processed signal in time domain and zoomed in

    periods_length = 1/peak_freqs[0]                   #get the length of a couple periods for the note
    four_periods = 4*periods_length                    
    start_time = 0.5                                   #pick a start time and define the end time
    end_time = start_time + four_periods
    start_id = int(start_time * rate)                  #find the locations of the start and end times
    end_id = int(end_time * rate)


    time_slice = time[start_id:end_id]                 #take a slice of everything from the start time to the end time
    signal_slice = signal[start_id:end_id]
    proc_slice = processed[start_id:end_id]
    plt.plot(time_slice, signal_slice, label='Guitar Note 1 Zoomed Signal')             #plot signal
    plt.plot(time_slice, proc_slice, linestyle="--", label="Processed Zoomed Signal")   #plot filtered signal
    plt.title("Guitar Note 1 Zoomed Waveform")
    plt.xlabel('Time (s)')
    plt.ylabel('Signal Amplitude')
    plt.legend()
    plt.show()

def plot_freq(fft_signal, signal, N, X):     #plot the signal in the frequency domain
    
    plt.plot(fft_signal[:N], (np.abs(X)/len(signal))*2, label='Guitar Note 1 FFT')      #plot the one-sided FFT frequency and signal, normalize the y values so they arent massive
    plt.title("Guitar Note 1 Frequency Spectrum")
    plt.xlabel('Freq (Hz)')
    plt.ylabel('FFT Amplitude |X(freq)|')
    plt.legend()
    plt.show()

def main():

    time, N, X, fft_signal = basic_calcs(signal,rate)

    peak_freqs = peaks(X,signal,fft_signal)

    processed = lowpass(peak_freqs, signal)

    plot_time(time, signal) #time plot

    plot_freq(fft_signal,signal, N, X) #frequency plot


    plot_time_period(time, signal, rate, processed, peak_freqs)

    print("Peak Frequencies: ", peak_freqs)                                 #print the found peak freqs for debugging

    print("Detected Note: ", find_note(peak_freqs))                         #display the detected note

    print(peak_freqs[0])

if __name__ == "__main__":
    main()


"""
unedited amplitude

plt.plot(fft_signal[:N], (np.abs(X)/len(signal))*2, label='Guitar Note 1 FFT')
plt.title("Guitar Note 1 Frequency Spectrum")
plt.xlabel('Freq (Hz)')
plt.ylabel('FFT Amplitude |X(freq)|')
plt.title('One-Sided FFT of Signal')
plt.legend()
plt.show()

"""


