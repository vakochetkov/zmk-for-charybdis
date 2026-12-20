# Zephyr module in this config repo (loaded by the ZMK build through zephyr/module.yml).
if(CONFIG_ZMK_ENDPOINT_LAYER)
  zephyr_library()
  zephyr_library_sources(src/endpoint_layer.c)
  zephyr_library_include_directories(${APPLICATION_SOURCE_DIR}/include)
endif()
