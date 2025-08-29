const express = require('express');
const bodyParser = require('body-parser'); // Laddar body-parser (används ej i denna fil)
const { exec } = require('child_process'); // För att köra externa kommandon
const { stdout, stderr } = require('process'); // Process-strömmar (används ej direkt)
require('dotenv').config(); // Laddar miljövariabler från .env

const app = express();
const port = 3000;

// GET-endpoint som tar emot ett värde i URL:en
app.get('/api/funds/:input_value', (req, res) => {
    const inputValue = req.params.input_value; // Hämtar parametern från URL:en

    const pythonPath = process.env.PYTHON_PATH; // Hämtar sökvägen till Python från miljövariabel
    // Kör Python-skriptet med inputValue som argument
    exec(`"${pythonPath}" morningstar/run.py "${inputValue}"`, (error, stdout, stderr) => {
        if (error) {
            console.error(`exec error: ${error}`); // Loggar fel om kommandot misslyckas
            return res.status(500).send('Failed to execute python script.'); // Returnerar felstatus
        }
        res.send(stdout); // Skickar skriptets standardutdata som svar
    });
});

// Startar HTTP-servern
app.listen(port, () => {
    console.log(`Server started on http://localhost:${port}`);
});
