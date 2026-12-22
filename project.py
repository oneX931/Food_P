from tkinter import Tk, Listbox, BooleanVar, ttk

listing = ("Фунчоза с креветками", "Овсянка на молоке",
"Пицца пепперони", "Салат Цезарь", "Салат Айсберг",
"Ровиоли со шпинатом", "Хинкали с бараниной", "Гречка",
"Шоколадный пирог", "Медовый торт", "Омлет", "Шоколадное печенье",
"Спаггети Болоньезе", "Мюсли в молоке", "Фруктовый салат",
"фруктовове мороженое", "Безлактозный пломбир", "Пельмени с курицей",
"Сырники", "Драники")
menu = [["фунчоза с креветками", "• Фунчоза\n• Креветки\n• Чеснок\n• Соевый соус"],
	["овсянка на молоке", "• Овсянка\n• Молоко"],
	["пицца пепперони", "• Тесто\n• Пепперони\n• Сыр\n• Соус для пиццы"],
	["салат цезарь", "• Курица\n• Листья салата\n• Овощи\n• Соус Цезарь"],
	["салат айсберг", "• Листья салата айсберг\n• Огурцы \n• Оливковое масло\n• Помидоры"],
	["ровиоли со шпинатом", "• Тесто\n• Брынза\n• Шпинат"],
	["хинкали с бараниной", "• Тесто\n• Баранина"],
	["гречка", "• Крупа\n• Соль"],
	["шоколадный пирог", "• Шоколад\n• Молоко\n• Сахар\n• Какао"],
	["медовый торт", "• Мёд\n• Сахар\n• Яйца\n• Мука"],
	["омлет", "• Яйца\n• Молоко\n• Соль"],
	["шоколадное печенье", "• Шоколад\n• Сода\n• Ванилин\n• Масло сливочное"],
	["спаггети болоньезе", "• Спаггети\n• Томатная паста\n• Чеснок\n• Соль"],
	["мюсли в молоке", "• Зерновые хлопья\n• Молоко"],
	["фруктовый салат", "• Авокадо\n• Апельсины\n• Яблоко\n• Лайм"],
	["фруктовове мороженое", "• Сливки\n• Сахар\n• Апельсин\n• Молоко"],
	["безлактозный пломбир", "• Сливки\n• Глазурь\n• Сахар\n• Сухое обезжиренное молоко"],
	["пельмени с курицей", "• Тесто\n• Курица"],
	["сырники", "• Творог\n• Яйца\n• Мука\n• Сахар"],
	["драники", "• Яйца\n• Картофель\n• Мука\n• Лук"]]
vegan = ["мясо", "яйцо", "лактоза"]
food = [{"name": "Фунчоза с креветками\n", "ingredients": ["морепродукты", "мясо"]},
	{"name": "Овсянка на молоке\n", "ingredients": ["лактоза"]},
	{"name": "Пицца Пепперони\n", "ingredients": ["мясо"]},
	{"name": "Салат Цезарь\n", "ingredients": ["овощи", "мясо"]},
	{"name": "Салат Айсберг\n", "ingredients": ["овощи"]},
	{"name": "Ровиоли со шпинатом\n", "ingredients": []},
	{"name": "Хинкали с бараниной\n", "ingredients": ["мясо"]},
	{"name": "Гречка\n", "ingredients": ["зёрна"]},
	{"name": "Шоколадный пирог\n", "ingredients": ["шоколад"]},
	{"name": "Медовый торт\n", "ingredients": ["мёд"]},
	{"name": "Омлет\n", "ingredients": ["яйца"]},
	{"name": "Шоколадное печенье\n", "ingredients": ["орехи", "шоколад"]},
	{"name": "Спаггети Болоньезе\n", "ingredients": ["овощи"]},
	{"name": "Мюсли в молоке\n", "ingredients": ["орехи", "лактоза"]},
	{"name": "Фруктовый салат\n", "ingredients": ["фрукты"]},
	{"name": "Фруктовове мороженое\n", "ingredients": ["фрукты", "лактоза"]},
	{"name": "Безлактозный пломбир\n", "ingredients": []},
	{"name": "Пельмени с курицей\n", "ingredients": ["мясо"]},
	{"name": "Сырники\n", "ingredients": ["яйца"]},
	{"name": "Драники\n", "ingredients": ["яйца", "овощи"]}]
valid = ["лактоза", "яйца", "орехи", "зёрна", "морепродукты",
	"шоколад", "овощи", "фрукты", "мёд", "мясо"]
filtering = []

def clear():
	for widget in root.winfo_children():
		widget.destroy()

def header(text):
	ttk.Label(root, text=text, font=("", 14, "bold"), wraplength=360).pack(anchor="w", padx=20, pady=(20, 10))

def button(text, command):
	ttk.Button(root, text=text, command=command).pack(side="bottom", fill="x", padx=20, pady=4, ipady=4)

def make_list(items):
	frame = ttk.Frame(root)
	frame.pack(fill="both", expand=True, padx=20, pady=5)
	box = Listbox(frame, font=("", 12), activestyle="none", exportselection=False)
	scroll = ttk.Scrollbar(frame, command=box.yview)
	box.configure(yscrollcommand=scroll.set)
	scroll.pack(side="right", fill="y")
	box.pack(side="left", fill="both", expand=True)
	for item in items:
		box.insert("end", item.strip())
	return box

def allergies():
	frame = ttk.LabelFrame(root, text="На что у вас аллергия?", padding=10)
	frame.pack(fill="x", padx=20, pady=10)
	choices = {}
	for index, name in enumerate(valid):
		choices[name] = BooleanVar()
		check = ttk.Checkbutton(frame, text=name.capitalize(), variable=choices[name], state="disabled")
		check.grid(row=index // 2, column=index % 2, sticky="w", padx=10, pady=3)
	return frame, choices

def confirm(allergic, vegetarian, choices):
	filtering.clear()
	if vegetarian.get():
		filtering.extend(vegan)
	if allergic.get():
		filtering.extend(name for name, choice in choices.items() if choice.get())
	filtered = [choose["name"]
		for choose in food
		if not any(ingredient in filtering for ingredient in
			choose["ingredients"])]
	show_menu(filtered)

def start():
	clear()
	filtering.clear()
	header("Кем вы являетесь?")
	allergic = BooleanVar()
	vegetarian = BooleanVar()

	def toggle():
		for check in frame.winfo_children():
			check.state(["!disabled"] if allergic.get() else ["disabled"])

	ttk.Checkbutton(root, text="Аллергик", variable=allergic, command=toggle).pack(anchor="w", padx=20, pady=3)
	ttk.Checkbutton(root, text="Вегетарианец", variable=vegetarian).pack(anchor="w", padx=20, pady=3)
	frame, choices = allergies()
	button("Выход", root.destroy)
	button("Всё меню", show_listing)
	button("Показать блюда", lambda: confirm(allergic, vegetarian, choices))

def show_listing():
	clear()
	header("Всё меню:")
	button("Назад", start)
	make_list(listing)

def show_menu(filtered):
	clear()
	header("Доступное меню:")
	button("Спасибо", start)
	composition = ttk.Label(root, text="Выберите блюдо, чтобы узнать состав", justify="left", font=("", 12), wraplength=360)
	composition.pack(side="bottom", anchor="w", padx=20, pady=10)
	box = make_list(filtered)

	def select(event):
		if box.curselection():
			dish = box.get(box.curselection()[0]).lower().strip()
			for name in menu:
				if name[0] == dish:
					composition["text"] = name[1]
					break

	box.bind("<<ListboxSelect>>", select)

root = Tk()
root.title("Подбор блюд")
root.geometry("400x600")
root.resizable(False, False)
ttk.Style().theme_use("clam")
root.configure(background=ttk.Style().lookup("TFrame", "background"))
start()
root.mainloop()
