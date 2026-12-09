from fastapi import HTTPException, status


class HeroAlreadyExistsError(Exception):
    pass


def exception_not_found(hero_id: int):
    return HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Hero with id '{hero_id}' was not found.",
    )
