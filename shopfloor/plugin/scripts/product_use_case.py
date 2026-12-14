"""The use case of every change `spec product`, `actor`, `job`, `subdomain`, `context`, `assign`, `reassign`, `plays`,
`unassign` and `drop` request of the product (i1545, i1605, decision 0208): the product loaded from product_store, asked
to act, and saved. It holds no rule of the product: the operation it is given (product_layer's, product_map's,
product_assign's or product_drop's) refuses what breaks one, and nothing is then kept."""
import product_store


def change(root, message, operation, *given):
    """The product kept in `root` as `operation` gives it back for `given`, committed with `message`."""
    product_store.kept(root, operation(product_store.read(root), *given), message)
