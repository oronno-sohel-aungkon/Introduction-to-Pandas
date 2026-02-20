import pandas as pd
import numpy as np

new_names = ['Arman', 'Abir', 'Rumi', 'Adi', 'Nilom', 'Ashika', 'Alif', 'Trisha', 'Shovon', 'Rayan']

exam_data = {
    'name': new_names,
    'score': [12.5, 9, 16.5, np.nan, 9, 20, 14.5, np.nan, 8, np.nan],
    'attempts': [1, 3, 2, 3, 2, 3, 1, 1, 2, 1],
    'qualify': ['yes', 'no', 'yes', 'no', 'no', 'yes', 'yes', 'no', 'no', 'yes']
}

# If you want a custom index/labels
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']

df = pd.DataFrame(exam_data, index=labels)

print("Summary of the basic information about this DataFrame and its data:")
print(df.info())