C="clang++ -std=c++20 -Ofast -march=native -Wno-everything"
b(){ cd /home/user/$1; python3 ../kk/src/dort_k.py src/$3 src/film4h.cpp src/$2 ../kk/src/kural_hiz.py; $C src/film4h.cpp -o film4h 2>&1 | grep -A3 error | cut -c1-300 | head -20; }
(b kk kural_kopuk.py film2.cpp)& (b ll kural_limon.py film.cpp)& wait
