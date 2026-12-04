"""Mask of a light (white) garment on a model photo: strict bright/neutral seed region refined with OpenCV GrabCut,
so shaded sides and sleeves are included. Used for back-view blanks."""
import numpy as np, cv2
from scipy import ndimage as ndi
from skimage import color
def garment_mask(a, seed=None, dil=45):
    H, W = a.shape[:2]; seed = seed or (W // 2, int(H * .45))
    lab = color.rgb2lab(a / 255.); L = lab[..., 0]; ch = np.hypot(lab[..., 1], lab[..., 2])
    bg = np.median(np.concatenate([L[0], L[:, 0], L[:, -1]]))
    m = (L > max(bg + 6, 80)) & (ch < 18); m = ndi.binary_opening(m, iterations=3)
    lbl, _ = ndi.label(m); m = ndi.binary_fill_holes(ndi.binary_closing(lbl == lbl[seed[1], seed[0]], iterations=4))
    gm = np.full((H, W), cv2.GC_BGD, np.uint8)
    gm[ndi.binary_dilation(m, iterations=dil)] = cv2.GC_PR_BGD
    gm[ndi.binary_dilation(m, iterations=8)] = cv2.GC_PR_FGD
    gm[ndi.binary_erosion(m, iterations=6)] = cv2.GC_FGD
    bgc = np.median(np.concatenate([lab[0], lab[:, 0], lab[:, -1]]), 0); dbg = np.linalg.norm(lab - bgc, axis=-1)
    near = ndi.binary_dilation(m, iterations=dil)
    gm[near & (ch < 9) & (dbg > 7) & (L > 40)] = cv2.GC_PR_FGD    # shaded white fabric (darker than the backdrop)
    gm[(ch > 22) & (gm != cv2.GC_FGD)] = cv2.GC_BGD          # skin, hair, denim, hat
    bgd = np.zeros((1, 65), np.float64); fgd = np.zeros((1, 65), np.float64)
    cv2.grabCut(cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_RGB2BGR), gm, None, bgd, fgd, 5, cv2.GC_INIT_WITH_MASK)
    out = (gm == cv2.GC_FGD) | (gm == cv2.GC_PR_FGD)
    out = ndi.binary_opening(out, iterations=2); lbl, _ = ndi.label(out); out = lbl == lbl[seed[1], seed[0]]
    out |= ndi.binary_dilation(out, iterations=40) & (ch < 10) & (dbg > 7) & (L > 45)   # shaded sleeve edges GrabCut drops
    return ndi.binary_fill_holes(ndi.binary_closing(out, iterations=3))

def cutout_mask(rgba, seed=None):
    """Garment mask from a background-removed cut-out (alpha): neutral fabric pixels of the subject, so shaded
    sleeve edges and cuffs are kept while skin, hair and denim are dropped."""
    a = rgba[..., :3].astype(float); al = rgba[..., 3]; H, W = al.shape; seed = seed or (W // 2, int(H * .45))
    lab = color.rgb2lab(a / 255.); L = lab[..., 0]; ch = np.hypot(lab[..., 1], lab[..., 2])
    m = (al > 128) & (L > 42) & (ch < 9)
    m = ndi.binary_opening(m, iterations=2); lbl, _ = ndi.label(m); m = lbl == lbl[seed[1], seed[0]]
    return ndi.binary_fill_holes(ndi.binary_closing(m, iterations=3)) & (al > 128)


def symmetrize(m, a, skip_top=200):
    """Back views are near-symmetric: fill sleeve/cuff gaps on one side (fabric shaded like the backdrop)
    from the mirrored mask, only on neutral bright pixels, below the shoulders."""
    from scipy import ndimage as ndi
    a = a.astype(float); H, W = m.shape; top = np.nonzero(m)[0].min()
    cx = int(np.median(np.nonzero(m[top + 150])[0]))
    mir = m[:, np.clip(2 * cx - np.arange(W), 0, W - 1)]
    add = mir & ~m & ((a.max(-1) - a.min(-1)) < 14) & (a.mean(-1) > 140); add[:top + skip_top] = False
    return ndi.binary_fill_holes(ndi.binary_closing(m | add, iterations=3))
