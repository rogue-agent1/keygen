#!/usr/bin/env python3
"""keygen - Generate cryptographic keys and tokens."""
import secrets, hashlib, base64, argparse, string, uuid, os

def main():
    p = argparse.ArgumentParser(description='Key/token generator')
    sub = p.add_subparsers(dest='cmd')
    
    hx = sub.add_parser('hex', help='Hex key')
    hx.add_argument('-n', '--bytes', type=int, default=32)
    hx.add_argument('-c', '--count', type=int, default=1)
    
    b6 = sub.add_parser('base64', help='Base64 key')
    b6.add_argument('-n', '--bytes', type=int, default=32)
    b6.add_argument('-u', '--urlsafe', action='store_true')
    
    tk = sub.add_parser('token', help='URL-safe token')
    tk.add_argument('-n', '--bytes', type=int, default=32)
    
    pw = sub.add_parser('password', help='Random password')
    pw.add_argument('-n', '--length', type=int, default=24)
    pw.add_argument('--no-special', action='store_true')
    pw.add_argument('-c', '--count', type=int, default=1)
    
    ap = sub.add_parser('api-key', help='API-key format')
    ap.add_argument('--prefix', default='sk')
    ap.add_argument('-c', '--count', type=int, default=1)
    
    ui = sub.add_parser('uuid', help='UUID')
    ui.add_argument('-v', '--version', type=int, default=4, choices=[1,4])
    ui.add_argument('-c', '--count', type=int, default=1)
    
    jw = sub.add_parser('jwt-secret', help='JWT-ready secret')
    jw.add_argument('-a', '--algo', choices=['HS256','HS384','HS512'], default='HS256')
    
    args = p.parse_args()
    if not args.cmd: p.print_help(); return
    
    if args.cmd == 'hex':
        for _ in range(args.count):
            print(secrets.token_hex(args.bytes))
    elif args.cmd == 'base64':
        fn = base64.urlsafe_b64encode if args.urlsafe else base64.b64encode
        print(fn(os.urandom(args.bytes)).decode())
    elif args.cmd == 'token':
        print(secrets.token_urlsafe(args.bytes))
    elif args.cmd == 'password':
        charset = string.ascii_letters + string.digits
        if not args.no_special: charset += '!@#$%^&*()-_=+'
        for _ in range(args.count):
            print(''.join(secrets.choice(charset) for _ in range(args.length)))
    elif args.cmd == 'api-key':
        for _ in range(args.count):
            key = secrets.token_urlsafe(32)
            print(f"{args.prefix}_{key}")
    elif args.cmd == 'uuid':
        for _ in range(args.count):
            print(uuid.uuid1() if args.version == 1 else uuid.uuid4())
    elif args.cmd == 'jwt-secret':
        bits = {'HS256': 32, 'HS384': 48, 'HS512': 64}
        key = base64.urlsafe_b64encode(os.urandom(bits[args.algo])).decode()
        print(f"Algorithm: {args.algo}")
        print(f"Secret:    {key}")

if __name__ == '__main__':
    main()
