def conv_out_shape(h, w, kernel, stride, padding):
    h_out = (h + 2 * padding - kernel) // stride + 1
    w_out = (w + 2 * padding - kernel) // stride + 1

    return (h_out, w_out)