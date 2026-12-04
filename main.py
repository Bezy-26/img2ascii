from PIL import Image
from termcolor import colored
import os

def GoodInput(Text):
    while True:
        try:
            Input = int(input(Text))
        except ValueError:
            print('Ошибка ввода. Попробуйте снова.')
            continue
        if 0 < Input:
            break
        else:
            print('Ошибка ввода. Попробуйте снова.')
    return Input

def GettingFile():
    files = [file for file in os.listdir('./input') if file[file.rfind('.')::].lower() in formats]
    QuanityOfFiles = len(files)
    if QuanityOfFiles < 1:
        print('Изображений не обнаружено')
        exit()

    print('Список файлов доступных для обработки: ', *[f'{files.index(file)+1}. {file}' for file in files], sep='\n')
    while True:
        fileNum = input('Ваш выбор: ')
        try:
            n = int(fileNum)
        except ValueError:
            print('Ошибка ввода. Попробуйте снова.')
            continue
        if 0 < n <= QuanityOfFiles:
            break
        else:
            print('Ошибка ввода. Попробуйте снова.')
    return Image.open(f'./input/{files[n-1]}')

def Resizing(img):
    imgAspectRatio = img.width/img.height
    while True:
        ResizeMode = input('Выберите способ изменения размера\n1. Кол-во строк.\n2. Кол-во символов с строке\nВаш выбор(по умолчанию 1): ')
        match ResizeMode:
            case '':
                Height = GoodInput('Желаемое количество строк в арте: ')
                Width = max(1, int(Height//0.5*imgAspectRatio))
                break
            case '1':
                Height = GoodInput('Желаемое количество строк в арте: ')
                Width = max(1, int(Height//0.5*imgAspectRatio))
                break
            case '2':
                Width = GoodInput('Желаемое количество символов в строке арта: ')
                Height = max(1, int(Width*0.5//imgAspectRatio))
                break
            case _:
                print('Ошибка ввода. Попробуйте снова.')

    return Height, Width, img.resize((Width, Height))

def Converting(pixels):
    for y in range(Height):
        line = ''
        lineNum = y * Width
        for x in range(Width):
            pixel = pixels[lineNum + x]
            line += colored(palette[round(sum(pixel)//len(pixel)/255*paletteMaxValue)], pixel)
        print(line)

palette = ' .,::;iltfLCG08@░▒▓█'
paletteMaxValue = len(palette)-1
formats = ['.avif', '.avifs', '.jfif', '.jpe', '.jpg', '.jpeg', '.png', '.gif', '.webp']

Height, Width, ResizedImg = Resizing(GettingFile())
Converting(ResizedImg.convert('RGB').get_flattened_data())