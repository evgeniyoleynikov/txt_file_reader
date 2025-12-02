import os
import tkinter as tk
from re import search
from tkinter import filedialog, Label, messagebox
from tkinter.scrolledtext import ScrolledText
from tkinter.ttk import Entry, Button, Frame;
import shutil;
import glob;
import asyncio;

#Глобальные переменные
#список всех текстовых файлов в данной папке
txt_files_list =[]
#результирующий список файлов, где найден искомый фрагмент текста
search_results = [];

#--------------------------------------------------------------------------
#Тут у нас будет список функций
def set_folder_name():
    global txt_files_list
    folder = filedialog.askdirectory();
    if len(folder) > 0:
        ed_fld_name.delete(0, tk.END);
        ed_fld_name.insert(0, folder);
        txt_files_list = [];
        #теперь найдем все текстовые файлы в этой папке
        for root, dirs, files in os.walk(folder):
            for file in files:
                if file.endswith(".txt"):
                    txt_files_list.append(os.path.join(root, file));
        #messagebox.showinfo(title="Список адресов файлов", message=str(txt_files_list));
#-----------------------------------------------------------------------------------------
#здесь у нас будет корутина для чтения текста из файла и поска в нем указанного фрагмента текста
async def find_in_file(path:str, search_text:str):
    global search_results
    try:
        file = open(path, "r", encoding="utf-8");
    except FileNotFoundError:
        return;
    try:
        text_from_file = file.read();
    except UnicodeDecodeError:
        return;
    #messagebox.showinfo("search_text", search_text);
    #messagebox.showinfo("text_from_file", text_from_file);
    file.close();
    if search_text in text_from_file:
        #messagebox.showinfo("Найдено",search_text);
        search_results.append(path);
#------------------------------------------------------------------------------------------
#процедура для запуска корутин чтения из файла
def start_search():
    global search_results;
    search_results = [];
    search_text = fragm_txt.get(1.0, tk.END).strip();
    if len(search_text)==0:
        messagebox.showinfo("Предупреждение !!!", "Не указан текст для поиска...");
        return;
    #messagebox.showinfo("search_txt", search_text);
    #очистим многострочный текстовый редактор
    res_txt.delete(1.0, tk.END);
    #теперь начнем запускать корутины
    for path in txt_files_list:
        asyncio.run(find_in_file(path, search_text));
    #а теперь выведем список файлов  многострочный текстовый редактор
    for path in search_results:
        res_txt.insert(tk.END, path+'\n');
#------------------------------------------------------------------------------------------
#теперь процедура для сохранения результатов в файл
def save_to_file():
    global search_results;
    file = open("result.txt", "w", encoding="utf-8");
    for path in search_results:
        file.write(path+'\n');
    file.close();
    messagebox.showinfo("Результат", "Данные успешно сохранены в файл !!!")
#------------------------------------------------------------------------------------------
#для начала построим интерфейс окна
root = tk.Tk()
root.title("Поиск текстовых фрагментов")
root.resizable(True, True)
#Frame
frame = tk.Frame(root);
frame.pack(padx=10, pady=10, fill="both", expand=True);
#1 -рядок - выбор папки - однострочный текстовый редактор +кнопка
ed_fld_name = Entry(frame, justify=tk.LEFT, width=50);
ed_fld_name.grid(row=0, column=0, padx=10, pady=10, sticky=tk.W);
#теперь кнопка
bt_sel_fld = Button(frame, text = "Выбор папки", command=set_folder_name)
bt_sel_fld.grid(row=0, column=1, padx=10, pady=10);
#теперь второй рядок, многострочное текстовое поле
fragm_txt = ScrolledText(frame, width=50, height=10, wrap=tk.WORD);
fragm_txt.grid(row=1, column=0, padx=10, pady=10);
#кнопка - искать фрагмент текста в файлах
bt_find_text = Button(frame, text="Искать текст", command=start_search);
bt_find_text.grid(row=1, column=1, padx=10, pady=10, sticky=tk.N);
#третий рядок - текстовая метка с надписью Результаты сканирования
lb_res = Label(frame, text="Результаты сканирования")
lb_res.grid(row=2, column=0, padx=10, pady=10, columnspan=2);
#4 рядок - вывод результатов сканирования в многострочное текствоое поле
res_txt = ScrolledText(frame, width=50, height=15, wrap=tk.WORD,
                       font=("Arial", 10));
res_txt.grid(row=3, column=0, padx=10, pady=10);
#кнопка - сохранить результаты в файл
btSaveToFile = Button(frame, text ="Сохранить в файл", command=save_to_file);
btSaveToFile.grid(row=3, column=1, padx=10, pady=10, sticky=tk.N);
#------------------------------------------------------------------------------

#запустим окно
root.mainloop()