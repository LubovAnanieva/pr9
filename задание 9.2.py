from PIL import Image
image = Image.open('-.-.jpg')

res_image = image.reduce(3)
res_image.save('-.-res.jpg')

mlr_image = image.transpose(Image.FLIP_LEFT_RIGHT)
mlr_image.save('-.-mlr.jpg')

mtb_image = image.transpose(Image.FLIP_TOP_BOTTOM)
mtb_image.save('-.-mtb.jpg')