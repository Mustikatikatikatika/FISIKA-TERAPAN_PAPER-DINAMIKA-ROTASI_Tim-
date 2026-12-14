
set terminal windows
set title "Verifikasi Solusi Numerik terhadap Solusi Analitik"
set xlabel "Waktu (s)"
set ylabel "Kecepatan Sudut (rad/s)"

set grid
set key bottom right
set border linewidth 1.2
set datafile separator ","

set style line 1 lc rgb "#15966B" lw 2.5
set style line 2 lc rgb "#2878B5" lw 2.0 dt 2

plot "D:/FISTER/Simulasi_Grafik/data/nominal.csv" \
     using 1:2 every ::1 with lines ls 1 \
     title "Solusi Numerik (RK45)", \
     "D:/FISTER/Simulasi_Grafik/data/nominal.csv" \
     using 1:3 every ::1 with lines ls 2 \
     title "Solusi Analitik"
