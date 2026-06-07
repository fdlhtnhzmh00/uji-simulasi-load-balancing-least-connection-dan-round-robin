const express = require('express');
const app = express();

const PORT = process.env.PORT || 3000;
const SERVER_ID = process.env.SERVER_ID || 'Unknown-Server';

// Endpoint normal (cepat)
app.get('/', (req, res) => {
    res.json({ server: SERVER_ID, message: 'Welcome to Concert Ticketing API' });
});

// Endpoint pemesanan tiket dengan simulasi beban kerja (delay acak)
app.get('/book-ticket', (req, res) => {
    // Delay acak antara 100ms hingga 1000ms untuk mensimulasikan proses pengecekan kursi dan payment gateway
    const delay = Math.floor(Math.random() * 900) + 100; 
    
    setTimeout(() => {
        res.json({ 
            server: SERVER_ID, 
            status: 'Booking Success', 
            processing_time_ms: delay 
        });
    }, delay);
});

app.listen(PORT, () => {
    console.log(`Server ${SERVER_ID} is running on port ${PORT}`);
});