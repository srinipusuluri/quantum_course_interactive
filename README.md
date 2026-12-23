# QuantumPath: Quantum Computing, QML & Quantum Finance

Static course portal (no build step). Live: https://srinipusuluri.github.io/quantum_course_interactive/

- 20 chapters in 5 sections: Quantum Foundations, Circuits and Algorithms, Real Hardware and Quantum Security, Quantum Machine Learning, Quantum in Fintech.
- Each chapter plays its narrated video and slides from Google Drive (embedded, no copies here), with chapter notes and a lab.
- Lab and demo code is in `code/<chapter>/`: `README.md` (lab guide), `_lab_starter.py`, `_lab_solution.py`, `_demo.py`. Python 3.10+ and NumPy, synthetic data, no API key.
- Run a file with `python <file>.py`, or in the chapter's Lab tab, which runs Python and NumPy in the page with Pyodide.
- Chapter list and notes: `data/lectures.json`.

Local preview: `python3 -m http.server 8000`
