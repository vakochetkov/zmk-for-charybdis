/*
 * Turn a keymap layer on or off from the active output endpoint
 * (BLE profile or USB). Used for the Mac/PC command mode of this keymap.
 *
 * SPDX-License-Identifier: MIT
 */

#define DT_DRV_COMPAT zmk_endpoint_layer

#include <zephyr/kernel.h>
#include <zephyr/init.h>
#include <zephyr/logging/log.h>

#include <zmk/endpoints.h>
#include <zmk/event_manager.h>
#include <zmk/events/endpoint_changed.h>
#include <zmk/keymap.h>

LOG_MODULE_DECLARE(zmk, CONFIG_ZMK_LOG_LEVEL);

BUILD_ASSERT(DT_NUM_INST_STATUS_OKAY(DT_DRV_COMPAT) == 1,
             "Exactly one zmk,endpoint-layer node is supported");

#define EL_OFF 0
#define EL_ON 1
#define EL_KEEP 2

static const uint8_t el_layer = DT_INST_PROP(0, layer);
static const uint8_t el_ble_states[] = DT_INST_PROP(0, ble_profile_states);
static const uint8_t el_usb_state = DT_INST_PROP(0, usb_state);

static void endpoint_layer_apply(struct zmk_endpoint_instance ep) {
    uint8_t state = EL_KEEP;

    switch (ep.transport) {
    case ZMK_TRANSPORT_USB:
        state = el_usb_state;
        break;
    case ZMK_TRANSPORT_BLE:
        if (ep.ble.profile_index >= 0 && ep.ble.profile_index < ARRAY_SIZE(el_ble_states)) {
            state = el_ble_states[ep.ble.profile_index];
        }
        break;
    }

    if (state == EL_ON) {
        LOG_DBG("endpoint layer %d on", el_layer);
        zmk_keymap_layer_activate(el_layer);
    } else if (state == EL_OFF) {
        LOG_DBG("endpoint layer %d off", el_layer);
        zmk_keymap_layer_deactivate(el_layer);
    }
}

static int endpoint_layer_listener(const zmk_event_t *eh) {
    const struct zmk_endpoint_changed *ev = as_zmk_endpoint_changed(eh);

    if (ev) {
        endpoint_layer_apply(ev->endpoint);
    }
    return ZMK_EV_EVENT_BUBBLE;
}

ZMK_LISTENER(endpoint_layer, endpoint_layer_listener);
ZMK_SUBSCRIPTION(endpoint_layer, zmk_endpoint_changed);

/* No endpoint_changed event is raised at boot when the output starts on USB,
 * so apply the current endpoint once after start-up as well. */
static void endpoint_layer_boot_cb(struct k_work *work) {
    endpoint_layer_apply(zmk_endpoints_selected());
}

static K_WORK_DELAYABLE_DEFINE(endpoint_layer_boot_work, endpoint_layer_boot_cb);

static int endpoint_layer_init(void) {
    k_work_schedule(&endpoint_layer_boot_work, K_SECONDS(2));
    return 0;
}

SYS_INIT(endpoint_layer_init, APPLICATION, CONFIG_APPLICATION_INIT_PRIORITY);
