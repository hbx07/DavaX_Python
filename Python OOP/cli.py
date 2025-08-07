import argparse
from app import pow_op, fib_op, fac_op

parser = argparse.ArgumentParser(description="Math CLI")
sub = parser.add_subparsers(dest="op", required=True)

p_pow = sub.add_parser("pow")
p_pow.add_argument("a", type=float)
p_pow.add_argument("b", type=float)

p_fib = sub.add_parser("fibonacci")
p_fib.add_argument("n", type=int)

p_fac = sub.add_parser("factorial")
p_fac.add_argument("number", type=int)

args = parser.parse_args()
if args.op == "pow":
    print(pow_op(args.a, args.b))
elif args.op == "fibonacci":
    print(fib_op(args.n))
elif args.op == "factorial":
    print(fac_op(args.number))