import numpy as np

def he_init(shape, seed=None):
    """
    He initialization.

    shape:
        (output_channels, input_channels,
         kernel_height, kernel_width)
    """

    rng = np.random.default_rng(seed)

    fan_in = shape[1] * shape[2] * shape[3]
    standard_deviation = np.sqrt(2.0 / fan_in)

    return rng.normal(
        loc=0.0,
        scale=standard_deviation,
        size=shape
    ).astype(np.float32)


def conv2d(input_data, weights, bias, stride=1, padding=0):
    """
    Operasi convolution 2D.

    input_data:
        (height, width, input_channels)

    weights:
        (output_channels, input_channels,
         kernel_height, kernel_width)

    bias:
        (output_channels,)

    return:
        (output_height, output_width, output_channels)
    """

    if padding > 0:
        input_data = np.pad(
            input_data,
            (
                (padding, padding),
                (padding, padding),
                (0, 0)
            ),
            mode="constant"
        )

    input_height, input_width, input_channels = input_data.shape

    (
        output_channels,
        weight_input_channels,
        kernel_height,
        kernel_width
    ) = weights.shape

    if input_channels != weight_input_channels:
        raise ValueError(
            f"Input memiliki {input_channels} channel, "
            f"sedangkan weight membutuhkan "
            f"{weight_input_channels} channel."
        )

    output_height = (
        input_height - kernel_height
    ) // stride + 1

    output_width = (
        input_width - kernel_width
    ) // stride + 1

    output = np.zeros(
        (
            output_height,
            output_width,
            output_channels
        ),
        dtype=np.float32
    )

    for output_channel in range(output_channels):
        current_weight = weights[
            output_channel
        ].transpose(1, 2, 0)

        for h in range(output_height):
            h_start = h * stride
            h_end = h_start + kernel_height

            for w in range(output_width):
                w_start = w * stride
                w_end = w_start + kernel_width

                region = input_data[
                    h_start:h_end,
                    w_start:w_end,
                    :
                ]

                output[h, w, output_channel] = (
                    np.sum(region * current_weight)
                    + bias[output_channel]
                )

    return output


def relu(input_data):
    """
    ReLU activation.
    """

    return np.maximum(input_data, 0.0)


def conv_layer(
    input_data,
    output_channels,
    kernel_size=3,
    stride=1,
    padding=1,
    seed=None
):
    """
    Satu convolutional layer:

    He initialization
    -> Conv2D
    -> ReLU
    """

    input_channels = input_data.shape[2]

    weight_shape = (
        output_channels,
        input_channels,
        kernel_size,
        kernel_size
    )

    weights = he_init(
        shape=weight_shape,
        seed=seed
    )

    bias = np.zeros(
        shape=(output_channels,),
        dtype=np.float32
    )

    output = conv2d(
        input_data=input_data,
        weights=weights,
        bias=bias,
        stride=stride,
        padding=padding
    )

    return relu(output)


def max_pooling(input_data, pool_size=2, stride=2):
    """
    Operasi max pooling.

    input_data:
        (height, width, channels)

    return:
        (output_height, output_width, channels)
    """

    input_height, input_width, input_channels = input_data.shape

    output_height = (
        input_height - pool_size
    ) // stride + 1

    output_width = (
        input_width - pool_size
    ) // stride + 1

    output = np.zeros(
        (
            output_height,
            output_width,
            input_channels
        ),
        dtype=np.float32
    )

    for channel in range(input_channels):
        for h in range(output_height):
            h_start = h * stride
            h_end = h_start + pool_size

            for w in range(output_width):
                w_start = w * stride
                w_end = w_start + pool_size

                region = input_data[
                    h_start:h_end,
                    w_start:w_end,
                    channel
                ]

                output[h, w, channel] = np.max(region)

    return output


# CODE
# Membaca seed
seed = int(input())

# Membaca 1024 nilai untuk setiap channel
red_channel = np.array(
    input().split(),
    dtype=np.float32
)

green_channel = np.array(
    input().split(),
    dtype=np.float32
)

blue_channel = np.array(
    input().split(),
    dtype=np.float32
)

# Mengubah setiap channel menjadi matriks 32 × 32
red_channel = red_channel.reshape(32, 32)
green_channel = green_channel.reshape(32, 32)
blue_channel = blue_channel.reshape(32, 32)

# Menggabungkan channel menjadi:
input_data = np.stack(
    (
        red_channel,
        green_channel,
        blue_channel
    ),
    axis=2
).astype(np.float32)


# BLOCK 1
# 32 x 32 x 3 -> 16 x 16 x 64

x = conv_layer(
    input_data=input_data,
    output_channels=64,
    seed=seed
)

x = conv_layer(
    input_data=x,
    output_channels=64,
    seed=seed
)

x = max_pooling(x)


# BLOCK 2
# 16 x 16 x 64 -> 8 x 8 x 128

x = conv_layer(
    input_data=x,
    output_channels=128,
    seed=seed
)

x = conv_layer(
    input_data=x,
    output_channels=128,
    seed=seed
)

x = max_pooling(x)


# BLOCK 3
# 8 x 8 x 128 -> 4 x 4 x 256

x = conv_layer(
    input_data=x,
    output_channels=256,
    seed=seed
)

x = conv_layer(
    input_data=x,
    output_channels=256,
    seed=seed
)

x = conv_layer(
    input_data=x,
    output_channels=256,
    seed=seed
)

x = max_pooling(x)

# BLOCK 4
# 4 x 4 x 256 -> 2 x 2 x 512

x = conv_layer(
    input_data=x,
    output_channels=512,
    seed=seed
)

x = conv_layer(
    input_data=x,
    output_channels=512,
    seed=seed
)

x = conv_layer(
    input_data=x,
    output_channels=512,
    seed=seed
)

x = max_pooling(x)

# BLOCK 5
# 2 x 2 x 512 -> 1 x 1 x 512

x = conv_layer(
    input_data=x,
    output_channels=512,
    seed=seed
)

x = conv_layer(
    input_data=x,
    output_channels=512,
    seed=seed
)

x = conv_layer(
    input_data=x,
    output_channels=512,
    seed=seed
)

x = max_pooling(x)


height, width, channels = x.shape
print(height, width, channels)
flattened_output = x.flatten()

print(
    " ".join(
        f"{value:.6f}"
        for value in flattened_output
    )
)