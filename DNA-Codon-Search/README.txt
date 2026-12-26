Problem A - Start and stop codons

SearchCodonStartFinish.py checks each DNA sequence for the first ATG
followed by an in-frame stop codon (TAA, TAG or TGA). Starting from
ATG, the program reads three bases at a time and stops at the first
matching stop codon.

Run the program with Python 3 from the DNA-Codon-Search folder:

python SearchCodonStartFinish.py

Choose 1 to enter one sequence per line. Press Enter on an empty
line to finish. Choose 2 to read sequences from a text file, separated
by spaces or line breaks. Only A, C, G and T are accepted, in either case.

The program prints the sequence from the start codon through the stop
codon and the positions of its first and last bases, counting from 1.

Example input: ccatgaaataa
Output:
Sequence 1
Start: 3 End: 11 Reading Frame: ATGAAATAA

GR

Πρόβλημα Α - Κωδικόνια έναρξης και λήξης

Το SearchCodonStartFinish.py ελέγχει κάθε αλληλουχία DNA για το πρώτο ATG που ακολουθείται από ένα κωδικόνιο λήξης (TAA, TAG ή TGA) στο ίδιο πλαίσιο ανάγνωσης. Ξεκινώντας από το ATG, το πρόγραμμα διαβάζει τρεις βάσεις κάθε φορά και σταματά στο πρώτο αντίστοιχο κωδικόνιο λήξης.

Εκτελέστε το πρόγραμμα με Python 3 από τον φάκελο DNA-Codon-Search:

python SearchCodonStartFinish.py

Επιλέξτε 1 για να εισαγάγετε μία αλληλουχία ανά γραμμή. Πατήστε Enter σε μια κενή γραμμή για να ολοκληρώσετε την εισαγωγή. Επιλέξτε 2 για να διαβάσετε αλληλουχίες από ένα αρχείο κειμένου, διαχωρισμένες με κενά ή αλλαγές γραμμής. Γίνονται δεκτές μόνο οι βάσεις A, C, G και T, σε πεζά ή κεφαλαία.

Το πρόγραμμα εμφανίζει την αλληλουχία από το κωδικόνιο έναρξης έως και το κωδικόνιο λήξης, καθώς και τις θέσεις της πρώτης και της τελευταίας βάσης της, με αρίθμηση από το 1.

Παράδειγμα εισόδου: ccatgaaataa

Αποτέλεσμα:

Αλληλουχία 1
Έναρξη: 3 Λήξη: 11 Πλαίσιο ανάγνωσης: ATGAAATAA
