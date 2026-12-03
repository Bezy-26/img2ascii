from PIL import Image
from termcolor import colored
import os


#Переменные
palette = ' .,::;iltfLCG08@░▒▓█'
paletteMaxValue = len(palette)-1
files = [file for file in os.listdir('./input') if file != 'Файлы сюда.txt']

#Получаем файл
print('Список файлов доступных для обработки: ', *[f'{files.index(file)+1}. {file}' for file in files], sep='\n')
img = Image.open(f'./input/{files[int(input('Выберите файл: '))-1]}')

#Подготавливаем к конвертации
imgAspectRatio = img.width/img.height

ResizeMode = input('Выберите способ изменения размера\n1. Кол-во строк.\n2. Кол-во символов с строке\nВаш выбор: ')
if ResizeMode == '1':
    NumberOfStrings = int(input('Желаемое количество строк в арте: '))
    img = img.resize((int(NumberOfStrings//0.5*imgAspectRatio), NumberOfStrings))
elif ResizeMode == '2':
    NumberOfSymbols = int(input('Желаемое количество символов в строке арта: '))
    img = img.resize((NumberOfSymbols, int(NumberOfSymbols*0.5)))

pixels = img.get_flattened_data()

#Конвертация
for y in range(img.height):
    line = ''
    lineNum = y * img.width
    for x in range(img.width):
        pixel = pixels[lineNum + x]
        line += colored(palette[round(sum(pixel)//len(pixel)/255*paletteMaxValue)], pixel)
    print(line)