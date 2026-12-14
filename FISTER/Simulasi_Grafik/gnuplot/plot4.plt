set terminal windows
set title "Respons Transien Percepatan Sudut Motor BLDC"
set xlabel "Waktu (s)"
set ylabel "Percepatan Sudut (rad/s^2)"

set grid
set key top right
set border linewidth 1.2
set datafile separator ","

set style line 1 lc rgb "#15966B" lw 2.5

plot "D:/FISTER/Simulasi_Grafik/data/nominal.csv" \
     using 1:4 every ::1 \
     with lines ls 1 \
     title "Percepatan Sudut BLDC"
