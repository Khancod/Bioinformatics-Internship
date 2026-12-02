import csv
import os

def parse_fasta(filepath):
    headers = []
    sequences = []
    current_seq = ""
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            if line.startswith(">"):
                if current_seq != "":
                    sequences.append(current_seq)
                    current_seq = ""
                headers.append(line[1:])
            else:
                current_seq = current_seq + line
        if current_seq != "":
            sequences.append(current_seq)
    return headers, sequences

def main():
    fasta_input_file = input("Enter the path to your FASTA file: ")
    output_csv_file = "fasta_analysis_results.csv"
    if not os.path.exists(fasta_input_file):
        print("File does not exist:", fasta_input_file)
        return
    print("Analyzing FASTA file...")
    headers, sequences = parse_fasta(fasta_input_file)
    with open(output_csv_file, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Header", "Length", "GC_Percent", "A_Count", "T_Count", "G_Count", "C_Count"])
        for i in range(len(headers)):
            header = headers[i]
            seq = sequences[i]
            length = len(seq)
            seq_upper = seq.upper()
            a = seq_upper.count("A")
            t = seq_upper.count("T")
            g = seq_upper.count("G")
            c = seq_upper.count("C")
            gc = ((g + c) / length) * 100 if length > 0 else 0.0
            writer.writerow([header, length, round(gc, 2), a, t, g, c])
    print("Done! Results written to:", output_csv_file)

if __name__ == '__main__':
    main()
