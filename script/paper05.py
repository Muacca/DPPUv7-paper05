"""Paper05 v2: explicit exact recomputation or saved-data figure rendering."""
import argparse
from pathlib import Path

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest='command',required=True)
    calc=commands.add_parser('recompute',help='Derive formulas and datasets into a new directory.')
    calc.add_argument('--output-dir',type=Path,required=True)
    plot=commands.add_parser('render',help='Read saved datasets and render figures; no recomputation.')
    plot.add_argument('--data-dir',type=Path,default=Path(__file__).resolve().parents[1]/'data/revised')
    plot.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args()
    if args.command=='recompute':
        from paper05_results.results import recompute
        result=recompute(args.output_dir)
        print('Wrote',len(result['files']),'datasets to',args.output_dir)
    else:
        from paper05_results.render import render
        print('Wrote',', '.join(render(args.data_dir,args.output_dir)))

if __name__=='__main__':main()
