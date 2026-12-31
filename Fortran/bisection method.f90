program bisectionMethod
    
    use, intrinsic :: iso_fortran_env, only: real64
    implicit none
    
    real(real64) :: a, b, tolerance
    integer :: iteration
    
    a = 0.0_real64
    b = 1.0_real64
    tolerance = 0.0005_real64
    iteration = 30
    
    call bisection(a, b, tolerance, iteration)
    
contains
    
    function f(x) result(y)
        real(real64), intent(in) :: x
        real(real64) :: y
        y = x - exp(-x)
    end function f
    
    subroutine print_line(n)
        integer, intent(in) :: n
        integer :: i
        do i = 1, n
            write(*, '(A)', advance = 'no') '-'
        end do
        write(*, *)
    end subroutine print_line
    
    subroutine bisection(a, b, tolerance, iteration)
        real(real64), intent(inout) :: a, b
        real(real64), intent(in) :: tolerance
        integer, intent(in) :: iteration
        
        integer :: i
        real(real64) :: m, fm, fa, errorBound
        
        print *, "The Bisection Method"
        call print_line(100)
        
        write(*, '(A5, 5A15)') 'n', 'a', 'b', 'm', 'f(m)', 'Error'
        call print_line(100)
        
        fa = f(a)
        
        do i = 1, iteration
            m = a + (b - a) / 2.0_real64
            fm = f(m)
            errorBound = (b - a) / 2.0_real64
            
            write (*, '(I5, 4F15.12, ES15.6)') i, a, b, m, fm, errorBound
            call print_line(100)
            
            if (fm == 0.0_real64 .or. errorBound < tolerance) then
                write(*, '(/, A, F20.15)') 'OUTPUT: x = ', m
                return
            end if
            if (fa * fm > 0.0_real64) then
                a = m
                fa = fm
            else 
                b = m
            end if
        end do
        
        print *, "Method fails after ", iteration, " iterations"
    end subroutine bisection
end program bisectionMethod











