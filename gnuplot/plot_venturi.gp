# Skrip Opsional Gnuplot untuk Simulasi Efek Venturi
# Jalankan dari direktori utama proyek (mekanika-fluida-venturi):
#     gnuplot gnuplot/plot_venturi.gp

set encoding utf8
set datafile separator whitespace
set grid ytics xtics lc rgb "#CCCCCC" lw 0.8
set border 15 lw 1.2
set tics nomirror out

set terminal pngcairo size 1000,660 enhanced font "Times New Roman,14"

set output "output/gambar1_kecepatan_vs_diameter_gnuplot.png"
set title "Hubungan Diameter Leher Pipa terhadap Kecepatan"
set xlabel "Diameter Leher Pipa (m)"
set ylabel "Kecepatan Fluida (m/s)"
unset key
plot "output/simulasi_venturi_100titik.dat" using 1:2 with lines lc rgb "#1F77B4" lw 2.2

set output "output/gambar2_tekanan_vs_diameter_gnuplot.png"
set title "Hubungan Diameter Leher Pipa terhadap Tekanan"
set xlabel "Diameter Leher Pipa (m)"
set ylabel "Perbedaan Tekanan (Pa)"
unset key
plot "output/simulasi_venturi_100titik.dat" using 1:3 with lines lc rgb "#1F77B4" lw 2.2

unset output
