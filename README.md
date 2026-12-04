# health-study-by-mustafa

Här är min individuella uppgift där jag analyserar datan från en hälsostudie med Python.

## Del 1

I del 1 undersöker jag datan från studiens 800 deltagare med statistik och tre diagram. Därefter simulerar jag sjukdomsförekomsten, beräknar ett konfidensintervall och testar om rökare har högre medelblodtryck än icke-rökare.

Koden, resultaten och mina förklaringar finns i `health_study.ipynb`.

Jag använder Mac, Python 3.14.7 och VS Code med tilläggen Python och Jupyter. Eftersom du troligtvis använder Windows har jag lagt med instruktioner för båda systemen.

Öppna projektmappen i VS Code och kör kommandona för ditt system i terminalen för att skapa och aktivera en virtuell miljö.

På Mac:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

På Windows med PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Installera paketen som behövs genom att köra:

```bash
python -m pip install -r requirements.txt
```

Öppna sedan `health_study.ipynb` och välj `.venv` som kernel. Klicka på Restart och sedan Run All för att köra allt från början.

Datan ligger i `data/health_study_dataset.csv`. Jag använder seed 42 så att simuleringen ger samma resultat när den körs från början.

## Del 2

Här har jag flyttat statistikberäkningen till en funktion i `health_analyzer.py` och skapat klassen `HealthAnalyzer` som använder den. Funktionen och klassen har docstrings som förklarar vad de gör.

Jag har också undersökt sambandet mellan ålder och blodtryck med linjär regression i NumPy. Resultatet visas i ett nytt diagram med deltagarnas värden och en regressionslinje.