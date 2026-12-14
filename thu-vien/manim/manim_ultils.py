from manim import *

tex_template = TexTemplate()
tex_template.add_to_preamble(
    r"""
\usepackage[utf8]{vietnam}
\usepackage{esvect}
\usepackage[left=3cm,right=3cm,top=1cm,bottom=1cm]{geometry}
"""
)
Tex.set_default(tex_template=tex_template)


def _va_loi_dvisvgm():
    """dvisvgm (MiKTeX) SẬP (mã −4, "Windows API error 87") khi thư mục hiện hành nằm trong D:\\OneDrive → Manim báo
    "does not support converting .dvi files to SVG" (laptop, 12/2026; chạy tay từ ổ C thì được). Manim chạy trong thư
    mục video (OneDrive) → gọi dvisvgm với cwd = thư mục file .dvi (C:\\video-tam\\manim\\Tex). Lệnh khác giữ nguyên."""
    import os
    import subprocess
    import manim.utils.tex_file_writing as tw
    goc = subprocess.run
    if getattr(tw.subprocess.run, "_va_dvisvgm", False):
        return

    def chay(cmd, *a, **k):
        if isinstance(cmd, (list, tuple)) and cmd and os.path.basename(str(cmd[0])).lower().startswith("dvisvgm") \
                and k.get("cwd") is None:
            k["cwd"] = os.path.dirname(os.path.abspath(str(cmd[-1])))
        return goc(cmd, *a, **k)

    chay._va_dvisvgm = True
    tw.subprocess.run = chay       # tw.subprocess là module subprocess chung: chỉ đổi cwd cho dvisvgm


_va_loi_dvisvgm()


def ir(a, b):  # inclusive range, useful for TransformByGlyphMap
    return list(range(a, b + 1))


class TransformByGlyphMap(AnimationGroup):
    def __init__(
        self,
        mobA,
        mobB,
        *glyph_map,
        replace=True,
        from_copy=False,
        show_indices=False,
        **kwargs,
    ):
        # replace=False does not work properly
        if from_copy:
            self.mobA = mobA.copy()
            self.replace = True
        else:
            self.mobA = mobA
            self.replace = replace
        self.mobB = mobB
        self.glyph_map = glyph_map
        self.show_indices = show_indices

        animations = []
        mentioned_from_indices = []
        mentioned_to_indices = []
        for from_indices, to_indices in self.glyph_map:
            print(from_indices, to_indices)
            if len(from_indices) == 0 and len(to_indices) == 0:
                self.show_indices = True
                continue
            elif len(to_indices) == 0:
                animations.append(
                    FadeOut(
                        VGroup(*[self.mobA[0][i] for i in from_indices]),
                        shift=self.mobB.get_center() - self.mobA.get_center(),
                    )
                )
            elif len(from_indices) == 0:
                animations.append(
                    FadeIn(
                        VGroup(*[self.mobB[0][j] for j in to_indices]),
                        shift=self.mobB.get_center() - self.mobA.get_center(),
                    )
                )
            else:
                animations.append(
                    Transform(
                        VGroup(
                            *[
                                (
                                    self.mobA[0][i].copy()
                                    if i in mentioned_from_indices
                                    else self.mobA[0][i]
                                )
                                for i in from_indices
                            ]
                        ),
                        VGroup(*[self.mobB[0][j] for j in to_indices]),
                        replace_mobject_with_target_in_scene=self.replace,
                    )
                )
            mentioned_from_indices.extend(from_indices)
            mentioned_to_indices.extend(to_indices)

        print(mentioned_from_indices, mentioned_to_indices)
        remaining_from_indices = list(
            set(range(len(self.mobA[0]))) - set(mentioned_from_indices)
        )
        remaining_from_indices.sort()
        remaining_to_indices = list(
            set(range(len(self.mobB[0]))) - set(mentioned_to_indices)
        )
        remaining_to_indices.sort()
        print(remaining_from_indices, remaining_to_indices)
        if (
            len(remaining_from_indices) == len(remaining_to_indices)
            and not self.show_indices
        ):
            for from_index, to_index in zip(
                remaining_from_indices, remaining_to_indices
            ):
                animations.append(
                    Transform(
                        self.mobA[0][from_index],
                        self.mobB[0][to_index],
                        replace_mobject_with_target_in_scene=self.replace,
                    )
                )
            super().__init__(*animations, **kwargs)
        else:
            print(
                f"From indices: {len(remaining_from_indices)}    To indices: {len(remaining_to_indices)}"
            )
            print("Showing indices...")
            super().__init__(
                Create(
                    index_labels(
                        self.mobA[0],
                        color=RED,
                        background_stroke_color=GOLD,
                        label_height=0.2,
                        background_stroke_width=1,
                    )
                ),
                FadeIn(self.mobB.next_to(self.mobA, DOWN), shift=DOWN),
                Create(
                    index_labels(
                        self.mobB[0],
                        color=RED,
                        background_stroke_color=GOLD,
                        label_height=0.2,
                        background_stroke_width=1,
                    )
                ),
                Wait(5),
                lag_ratio=0.5,
            )


def search_shape_in_text(text: VMobject, shape: VMobject, index=0, threshold=None):
    """Receives two VMobjects resulting from rendering text (either by Tex, Text
    or MathTex) and looks for occurrences of the second in the first, but comparing
    the shapes and not the text itself.

    In essence, it goes through all the elements of text[index] grouped according to the
    number of elements of shape[0], and for each group it calculates a hash of
    both shapes and compares them.

    It returns a list with all the indices of text[index] where it was found. Each
    element of that list is a slice because the text may span more than one
    element of text[0].

    The parameter threshold influences the result. With its default value of None
    the matching of shapes can produce some false positives (but this is how manim's
    TransformMatchingShapes works too). You can give it very large values (above 100000)
    to reduce the chance of false positives, at the cost of a little longer run time.

    Example (changing the color of all x's):
       gx = MathTex(r'''
            g(x) = \begin{cases}
            x(2-x) &(|x-1| \leq 1) \\
            0 &(|x-1| > 1)
            \end{cases}''')
        self.add(gx)
        self.wait()
        self.play(*[
            Transform(gx[0][group], MathTex("a").move_to(gx[0][group]), path_arc=-PI)
            for group in search_shape_in_text(gx, MathTex("x"))
        ])
        self.wait()
    """

    def get_mobject_key(mobject: Mobject) -> int:
        mobject.save_state().center().scale_to_fit_height(1)
        r = np.array2string(
            mobject.points,
            precision=2,
            separator=" ",
            suppress_small=True,
            threshold=threshold,
        )
        r = r.replace("-0. ", " 0. ")
        mobject.restore()
        return hash(r)

    results = []
    l = len(shape.submobjects[0])
    shape_aux = VMobject()
    shape_aux.points = np.concatenate([p.points for p in shape.submobjects[0]])
    for i in range(len(text.submobjects[index]) - l + 1):
        subtext = VMobject()
        subtext.points = np.concatenate(
            [p.points for p in text.submobjects[index][i : i + l]]
        )
        if get_mobject_key(subtext) == get_mobject_key(shape_aux):
            results.append(slice(i, i + l))
    return results


def search_shapes_in_text(text: VMobject, shapes: list[VMobject], index=0):
    """Like the previous one, but receives a list of possible sub-texts to search for.
    Example (replaces all x's, both normal and small ones,
    which have a different shape):
        gx = MathTex(r'''
            \sum_{x=0}^\infty \frac{1}{x!} = e^x
            ''').scale(3)
        self.add(gx)
        self.wait()
        self.play(*[
            gx[0][group].animate.set_color(YELLOW)
            for group in search_shapes_in_text(gx, [MathTex("x"), MathTex("^x")])
        ])
        self.wait()
    """
    results = []
    for shape in shapes:
        results += search_shape_in_text(text, shape, index)
    return results


def group_shapes_in_text(text: VMobject, shapes: VMobject | list[VMobject], index=0):
    """
    This functions receives a text in which it has to search a given shape (or list of shapes)
    It returns a VGroup with the shapes found in the text
    It is a usability improvement with respect to search_shape_in_text, because it directly returns
    a group of VMobjects instead of index slices. It also accepts a list or a single shape.
    Example of use (replaces all x's, both normal and small ones,
    which have a different shape):
        gx = MathTex(r'''
            \sum_{x=0}^\infty \frac{1}{x!} = e^x
            ''').scale(3)
        self.add(gx)
        self.wait()
        results = group_shapes_in_text(gx, [MathTex("x"), MathTex("^x")])
        self.play(results.animate.set_color(YELLOW))
        self.wait()
    """
    if isinstance(shapes, VMobject):
        shapes = [shapes]
    results = search_shapes_in_text(text, shapes, index)
    return VGroup(*[text[index][s] for s in results])


def colorize_similar_tex(eq, config, index=0):
    # Small adition (inspired by VirusMinus8 discord user
    """
    This function receives a Tex or MathTex object and a dictionary. The dictionary keys
    are strings and the values are colors. The strings are rendered through MathTex
    and the resulting shape is searched in eq. All occurences are changed to the given
    color. If an index is provided, the search happens only inside `eq[index]`, for the
    case it has several submobject. index=0 searchs all the submobjects.
    """
    for key, color in config.items():
        group_shapes_in_text(eq, MathTex(key), index).set_color(color)
    return eq


def all_sizes_symbol(txt: str):
    """Builds a list of Tex objects with the same symbol in different sizes,
    which can be useful to find the symbol in a formula, no matter if it appears
    as a subscript, superscript, etc.

    Example of use:

        g = group_shapes_in_text(eq, all_sizes_symbol("x+1"))
        g.set_color(RED)

    this will make red all appearances of "x+1", at any size, in the formula eq

    """
    sizes = [r"\displaystyle", r"\textstyle", r"\scriptstyle", r"\scriptscriptstyle"]
    return [Tex(f"${size} {txt}$") for size in sizes]
