import cv2
import numpy as np

# source = cv2.imread('C:\\Users\\Admin\\Pictures\\Pokemon\\JL2G_EN_3.png', 0)
# data = source.tolist()
# height = len(data)
# width = len(data[0])

# ####################
# target_height = height * 2
# target_width = width * 2

# ####################
# target = [[0] * target_width for _ in range(target_height)]

# for i in range(height):
#     for j in range(width):
#         target[i*2][j*2] = data[i][j]
#         target[i*2+1][j*2] = data[i][j]
#         target[i*2][j*2+1] = data[i][j]
#         target[i*2+1][j*2+1] = data[i][j]

# target_cv = cv2.resize(
#     source,
#     None,
#     fx=2,
#     fy=2,
#     interpolation=cv2.INTER_CUBIC
# )

# cv2.imwrite('C:\\Users\\Admin\\My project\\Python\\img\\testImg.png', np.array(target, dtype=np.uint8))
# cv2.imwrite('C:\\Users\\Admin\\My project\\Python\\img\\testImg_cv.png', np.array(target_cv, dtype=np.uint8))

def read_img(path):
    img = cv2.imread(path, 0)
    return img

def get_data(img):
    data = img.tolist()
    return data

def get_size(data):
    height = len(data)
    width = len(data[0])
    return height, width

def scale_img_double_add_raw_pixelz(data, height, width):
    target_height = height * 2
    target_width = width * 2
    target = [[0] * target_width for _ in range(target_height)]
    for i in range(height):
        for j in range(width):
            target[i*2][j*2] = data[i][j]
            target[i*2+1][j*2] = data[i][j]
            target[i*2][j*2+1] = data[i][j]
            target[i*2+1][j*2+1] = data[i][j]
    return target

def scale_img_double_without_pixelz(data, height, width):
    target_height = height * 2
    target_width = width * 2
    target = [[0] * target_width for _ in range(target_height)]
    for i in range(height):
        for j in range(width):
            target[i*2][j*2] = data[i][j]
    return target

def scale_img_with_cv2(img, x, y):
    target = cv2.resize(
        img,
        None,
        fx=x,
        fy=y,
        interpolation=cv2.INTER_CUBIC
    )
    return target

def scale_img_double_with_add_before_pixelz(data, height, width):
    target_height = height * 2
    target_width = width * 2
    target = [[None] * target_width for _ in range(target_height)]
    # copy gốc
    for i in range(height):
        for j in range(width):
            target[i*2][j*2] = data[i][j]

    # fill ngang
    for i in range(target_height):
        for j in range(1, target_width):
            if target[i][j] is None:
                target[i][j] = target[i][j - 1]

    # fill dọc
    for i in range(1, target_height):
        for j in range(target_width):
            if target[i][j] is None:
                target[i][j] = target[i - 1][j]

    return target

def linear_interpolation(p1, p2, x):
    x1, y1 = p1
    x2, y2 = p2
    part1 = (x2 - x) / (x2 - x1) * y1
    part2 = (x - x1) / (x2 - x1) * y2
    if (x1 == x2):
        return y1
    return part1 + part2

def find_end_point(start_point, target, target_width):
    i, j = start_point
    while j < target_width and target[i][j] is None:
        j += 1
    if j == target_width:
        return start_point
    return (i, j)

if __name__ == '__main__':
    img = read_img(".\\sourceImg\\JL2G_EN_3.png")
    data = get_data(img)
    height, width = get_size(data)
    target_double_add_raw_pixelz = scale_img_double_add_raw_pixelz(data, height, width)
    target_double_without_pixelz = scale_img_double_without_pixelz(data, height, width)
    target_cv2 = scale_img_with_cv2(img, 2, 2)
    target_double_with_add_before_pixelz = scale_img_double_with_add_before_pixelz(data, height, width)
    cv2.imwrite('.\\img\\testImg_double_add_raw_pixelz.png', np.array(target_double_add_raw_pixelz, dtype=np.uint8))
    cv2.imwrite('.\\img\\testImg_double_without_pixelz.png', np.array(target_double_without_pixelz, dtype=np.uint8))
    cv2.imwrite('.\\img\\testImg_cv2.png', np.array(target_cv2, dtype=np.uint8))
    cv2.imwrite('.\\img\\testImg_double_with_add_before_pixelz.png', np.array(target_double_with_add_before_pixelz, dtype=np.uint8))