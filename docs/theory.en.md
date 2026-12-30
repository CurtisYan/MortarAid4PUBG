# PUBG ranging theory

[Back to the README](../README.en.md) · [中文](theory.md)

1. Use a 100m map grid as scale calibration.
2. Apply elevation-angle correction.

We combine projectile motion with geometric elevation relation:

```math
y = - \frac{g}{2v_0^2 \cos^2{\theta}} x^2 + x\tan{\theta}
```

```math
\tan{\beta} = \frac{H}{L}
```

Here, $\theta$ is mortar elevation, $v_0$ is muzzle velocity, and $g$ is gravity.

The target value is $R$ (the mortar setting this tool outputs).

![Diagram of horizontal distance and elevation in PUBG ranging](../img/image.png)

For uphill shots, elevation $\beta$ is included.

In PUBG, in-game observation puts the elevation at approximately 45° for a 700 m range. The original screenshots show the comparison.

**121 m range** with a steeper elevation.

![PUBG mortar elevation at 121 m](../img/121m.png)

**700 m range** with an elevation of approximately 45°.

![PUBG mortar elevation at 700 m](../img/700m.png)

Substituting $\theta = 45^\circ$ gives

```math
R = \frac{v_0^2\sin{2\theta}}{g} = \frac{v_0^2}{g}
```

$R$ here is theoretical max horizontal range on level ground.

For target $(L, H)$, substituting into projectile equation yields:

```math
\tan{\theta} = \frac{H}{L - \frac{L^2}{R}}
```

And then:

```math
\begin{aligned}
A &= \frac{HLv_0^2}{g} + L^3, \\
D &= A^2 - (H^2 + L^2)\left(L^4 + \frac{2HLv_0^2}{g}\right), \\
R &= \frac{A \pm \sqrt{D}}{H^2 + L^2}.
\end{aligned}
```

Using $\tan{\beta} = \frac{H}{L}$ and $M = \frac{v_0^2}{g}$ (set as 700m in practice), we get:

```math
R = \frac{L + \tan{\beta}(M - \sqrt{M^2 - 2LM\tan{\beta} - L^2})}{\tan^2{\beta} + 1}
```

So the implementation becomes:

- Compute $L$ from scale points.
- Compute $\beta$ from screen-space elevation.
- Solve for mortar setting $R$.

## References

> [1] 绝地King-of-Mortar. PUBG mortar formula derivation, XiaoHeihe, 2025-01-03.
> https://api.xiaoheihe.cn/v3/bbs/app/api/web/share?link_id=b7a56f9c397c
>
> [2] 一只黄小娥. Bilibili, 2024-10-03.
> https://www.bilibili.com/video/BV1Ub4VeyEFA/?vd_source=56c580e6d408a69243bf3cc1af31f92d
>
> [3] 一只黄小娥. Mortar range tool (manual version) history, 2025/12/6.
> https://www.yzhxe.cn/file-downloads/1/4
