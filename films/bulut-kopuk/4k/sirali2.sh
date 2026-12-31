V=/home/user/animation-project-skill-by-shaawn/outputs/bevira/v2/venv/bin/python
b(){ cd /home/user/$1; $V buyut.py kare/$3.png b/$2.png 1 && echo $1 $2 $(date +%T); }; export -f b; export V
{ for i in "kk k_s6 kirp/s6" "kk k_s6a kirp/s6a" "kk k_s6b kirp/s6b" "kk k_kol5_ham kirp/kol5" "ll k_kole k_kole" "kk k_s1f kirp/s1f" "kk k_s1g kirp/s1g" "kk k_s1d kirp/s1d" "kk k_s1c kirp/s1c" "kk s6p s6p" "ll e1 e1" "kk s5p s5p" "ll e2 e2" "kk s5pd s5pd" "ll a1 a1" "kk s2b s2b" "ll a2 a2"; do echo b $i; done; } | xargs -P4 -I{} bash -c '{}'
cd /home/user/kk; $V maske.py s1f s1g s1d s1c s5p s6p s2b; cd ../ll; $V maske.py a1 e1; echo HEPSI2
