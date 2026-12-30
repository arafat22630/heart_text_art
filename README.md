# heart_text_art
# 💖 Rainbow Text Heart

A Python Turtle animation that draws a layered rainbow heart using any word or name you type.

## ✨ Features

- **Custom text:** enter a name, word or short message in a pop-up box
- **Nine layers:** each heart is slightly larger and has its own color
- **Animated drawing:** watch the heart build from the inside out
- **No external packages:** uses only `turtle` and `math`

## 📋 Requirements

- Python 3 with Tkinter (included in most Windows and macOS installers)
- On Ubuntu/Debian, if Tkinter is missing: `sudo apt install python3-tk`

## 🚀 Usage

```bash
python "layer heart.py"
```

1. Type your text in the pop-up box (for example, `love`).
2. Click **OK**.
3. Watch the heart draw itself.

Short words give the cleanest shape.

## 🧮 How It Works

The shape comes from the parametric heart curve:

```
x = 16 sin³(t)
y = 13 cos(t) − 5 cos(2t) − 2 cos(3t) − cos(4t)
```

For each of the 9 layers (scale 11 to 19), the script calculates 120 points along the curve and writes your text at each one.

## 🎨 Customization

| What to change | In the code |
|---|---|
| Colors | the `colors` list |
| Number and size of layers | `range(11, 20)` |
| Text density | `120` (change it in both places) |
| Drawing speed | `t.speed(5)` (use `0` for fastest) |
| Font | `("Arial", 10, "bold")` |
| Background | `screen.bgcolor("black")` |

## 🤝 Contributing

Forks and pull requests are welcome.

## 👤 Author

**Arafat** (Edits by Arafat)

---

⭐ If you like this project, give it a star!
