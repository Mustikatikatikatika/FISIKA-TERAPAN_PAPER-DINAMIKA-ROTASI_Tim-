
set terminal windows
set title "Pengaruh Koefisien Hambat terhadap Kecepatan Sudut"
set xlabel "Waktu (s)"
set ylabel "Kecepatan Sudut (rad/s)"

set grid
set key bottom right
set border linewidth 1.2
set datafile separator ","

set style line 1 lc rgb "#15966B" lw 2.5
set style line 2 lc rgb "#2878B5" lw 2.5
set style line 3 lc rgb "#D68B27" lw 2.5

plot "D:/FISTER/Simulasi_Grafik/data/drag_0.5.csv" \
     using 1:2 every ::1 with lines ls 1 title "kQ = 0.5 kQ0", \
     "D:/FISTER/Simulasi_Grafik/data/drag_1.0.csv" \
     using 1:2 every ::1 with lines ls 2 title "kQ = 1.0 kQ0", \
     "D:/FISTER/Simulasi_Grafik/data/drag_1.5.csv" \
     using 1:2 every ::1 with lines ls 3 title "kQ = 1.5 kQ0"
