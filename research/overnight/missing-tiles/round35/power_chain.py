"""Round 35 addendum: A4 (48 V into the package) and tile-tech R4-5 (on-package IVR) as one chain or alternatives.
Heat: tile-tech C21/C21b/C21c on locked B6c at 2 kW, canon VC-fin dock: base 94.7 C, ~0.034 K per W of on-package
regulator loss (C21c fit). Efficiencies: R4-5 IVR 97 % (tile-tech R11), DrGaN 48 V single stage ~92 % (C21c),
48->12 V GaN intermediate stage ~97.5 % (A), dock/board 48->12-20 V conversion ~97 % (A). Ball current ~0.5 A/ball (A)."""
P=2000
cases=[("A4 alone: 48 V in, single-stage 48->0.8 V on package (DrGaN)",[("pkg",0.92)],48),
("R4-5 alone: 12-20 V bus, IVR 97 % on package (48->12-20 V in dock/board)",[("off",0.97),("pkg",0.97)],16),
("Chain: 48 V in, 48->12 V GaN stage at package edge, then R4-5 IVR",[("pkg",0.975),("pkg",0.97)],48),
("Chain, first stage on the board next to the package",[("off",0.975),("pkg",0.97)],12)]
L=["# Package power chain options at 2 kW\n","| Option | End-to-end eff. | On-package loss W | Peak C (B6c, fit) | Input current A | Supply balls (~0.5 A/ball, A) |","|---|---|---|---|---|---|"]
for name,stages,vin in cases:
    p=P; loss_pkg=0
    for where,eta in reversed(stages):
        pin=p/eta
        if where=="pkg": loss_pkg+=pin-p
        p=pin
    eff=P/p
    cur=(p if stages[0][0]=="pkg" else (p*stages[0][1]))/vin   # current entering the package
    L.append(f"| {name} | {eff*100:.1f} % | {loss_pkg:.0f} | {94.7+0.034*loss_pkg:.1f} | {cur:.0f} | ~{cur/0.5:.0f} |")
open('power_chain.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
