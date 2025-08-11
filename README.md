# 🧮 Calculator
 
Acest proiect este un microserviciu matematic dezvoltat în Python, care expune o interfață web pentru calculul de:
- Fibonacci (`fib`)
- Factorial (`fact`)
- Putere (`pow`)
 
Cererile sunt procesate asincron într-un **worker thread** și sunt salvate într-o bază de date `SQLite`. Interfața web este construită cu **FastAPI** și **Jinja2**.
 
---
 
## 🚀 Funcționalități
 
- ✔️ UI în browser pentru selectarea operației și a argumentelor
- ✔️ Procesare asincronă cu `queue.Queue` și `threading.Thread`
- ✔️ Persistență locală cu `SQLite`
- ✔️ Salvarea fiecărei cereri și rezultat
- ✔️ Vizualizarea ultimului rezultat direct în UI
 
---
 
## 🛠️ Tehnologii folosite
 
- [FastAPI](https://fastapi.tiangolo.com/)
- [Jinja2](https://jinja.palletsprojects.com/)
- [SQLite](https://www.sqlite.org/index.html)
- `threading`, `queue` (Python stdlib)
- `Pydantic` (pentru validare)
 
 