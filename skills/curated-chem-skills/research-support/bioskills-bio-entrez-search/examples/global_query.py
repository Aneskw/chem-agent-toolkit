'''Cross-database counts using current per-database ESearch calls.'''
# Reference: biopython 1.83+, entrez direct 21.0+ | Verify API if version differs
from Bio import Entrez
import time

Entrez.email = 'your.email@example.com'

DELAY = 0.34
CURATED_DBS = ['pubmed', 'pmc', 'nucleotide', 'protein', 'gene', 'sra', 'gds', 'bioproject', 'biosample', 'clinvar']


def loop_esearch_counts(term, dbs):
    '''Authoritative per-database counts via ESearch. Slower but never lags the indexes.'''
    counts = {}
    for db in dbs:
        h = Entrez.esearch(db=db, term=term, retmax=0)
        r = Entrez.read(h); h.close()
        counts[db] = int(r['Count'])
        time.sleep(DELAY)
    return counts


if __name__ == '__main__':
    print('=== Per-database ESearch counts ===')
    counts = loop_esearch_counts('CRISPR', CURATED_DBS)
    for db in sorted(counts, key=counts.get, reverse=True):
        print(f'  {db:<15} {counts[db]:>10,}')
