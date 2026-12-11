# Time of Flight Lab

!!! tip "Showing the kit to students?"
    Print the one-page guide
    [How to Demo the Time-of-Flight Lab](how-to-demo.html). It walks you
    through setup and a five-minute, hands-on demo, and fits on one
    8.5 × 11 sheet.

## Video Demonstration
<iframe width="560" height="315" src="https://www.youtube.com/embed/e8WJgGWnEjI?si=DsQ5EMJJyg4VAPfJ" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

Link to video: [https://www.youtube.com/watch?v=e8WJgGWnEjI](https://www.youtube.com/watch?v=e8WJgGWnEjI)

This is a demonstration of the VL53L0X time-of-flight distance sensor.  As I move my hand to and from the sensor, you can see the distance on the display.  The height of the point on the chart indicates how far your hand is from the sensor on the right of the device.

Note that the chart scrolls after it has more than 128 values.

If the sensor does not get a valid distance, it stops scrolling.

Take special note how fast the response is.  You can quickly move your hand back and forth to create waves.

During our "Robot Days" event kids just loved this demonstration!  They love to make different shapes on the display by changing their hand position.  The display is very responsive!

To create this project, I used a Cytron Maker Pi RP2040 with NeoPixel LEDs, a speaker, and an OLED display.

I will also create a future demo using the Raspberry Pi Pico to reduce project costs.  The code will be very similar, but the connections might change a bit.

The code is available on the MicroPython for Kids GitHub repository:

https://github.com/dmccreary/learning-micropython/blob/main/src/sensors/time-of-flight/tof-oled-display-test.py